import streamlit as st
import torch
import torch.nn as nn

from PIL import Image
from pathlib import Path
import time
import os
import random

from torchvision import transforms
from torchvision.models import resnet50

from data import BREEDS, BREED_INFO, PRODUCTS, TEMP_INFO
from recommender import get_prediction_based_products, price_tier_label

st.html("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;600&family=DM+Sans:wght@300;400;500&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
""")

MODEL_PATH = "kucing.pth"
NUM_CLASSES = 5


# ─────────────────────────────────────────
# MODEL
# ─────────────────────────────────────────

def create_model():

    class CatBreedClassifier(nn.Module):
        def __init__(self):
            super().__init__()
            self.backbone = resnet50(weights=None)
            in_features = self.backbone.fc.in_features
            self.backbone.fc = nn.Sequential(
                nn.Linear(in_features, 512),
                nn.BatchNorm1d(512),
                nn.ReLU(inplace=True),
                nn.Dropout(0.5),

                nn.Linear(512, 256),
                nn.BatchNorm1d(256),
                nn.ReLU(inplace=True),
                nn.Dropout(0.25),

                nn.Linear(256, NUM_CLASSES),
            )

        def forward(self, x):
            return self.backbone(x)

    return CatBreedClassifier()


def load_model():
    model = create_model()

    if not os.path.exists(MODEL_PATH):
        return model, False

    try:
        checkpoint = torch.load(MODEL_PATH, map_location="cpu")

        if isinstance(checkpoint, dict):
            for key in ("model_state", "model_state_dict", "state_dict"):
                if key in checkpoint:
                    model.load_state_dict(checkpoint[key])
                    break
            else:
                model.load_state_dict(checkpoint)
        else:
            model.load_state_dict(checkpoint)

        model.eval()
        return model, True

    except Exception as e:
        st.error(f"Gagal memuat model:\n{e}")
        return model, False


def preprocess_image(img):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
    return transform(img).unsqueeze(0)


def predict(model, img, breeds):
    tensor = preprocess_image(img)

    with torch.no_grad():
        output = model(tensor)
        probs = torch.softmax(output, dim=1)[0]

    top_k = min(5, len(breeds))
    values, indices = torch.topk(probs, top_k)

    return [
        {"breed": breeds[idx.item()], "confidence": float(value)}
        for value, idx in zip(values, indices)
    ]


def fake_predict(breeds):
    """Dipakai hanya kalau file model tidak ditemukan, untuk demo UI."""
    sample_size = min(5, len(breeds))
    shuffled = random.sample(breeds, sample_size)
    raw = sorted([random.random() for _ in range(sample_size)], reverse=True)
    total = sum(raw)
    return [{"breed": b, "confidence": c / total} for b, c in zip(shuffled, raw)]


@st.cache_resource
def get_model():
    return load_model()


# ─────────────────────────────────────────
# PAGE CONFIG & CSS
# ─────────────────────────────────────────

st.set_page_config(
    page_title="Klasifikasi Ras Kucing Menggunakan ResNet50",
    page_icon="🐱",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def load_css():
    css_file = Path("assets/style.css")
    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.html(f"<style>{f.read()}</style>")


load_css()


# ─────────────────────────────────────────
# RENDER — PRODUCT CARDS (shared)
# ─────────────────────────────────────────

def render_product_grid(products, title, subtitle, show_match=False):
    if not products:
        st.html(
            """
            <div style="text-align:center; padding:2rem; color:var(--text3);
                        border:1px dashed var(--border2); border-radius:16px;">
                Tidak ada produk yang cocok dengan filter ini. Coba longgarkan prioritas atau budget.
            </div>
            """
        )
        return

    html = f"""
    <div class="products-section">
        <div class="products-title">{title}</div>
        <div class="products-sub">{subtitle}</div>
        <div class="products-grid">
    """

    # for p in products:
    #     match_badge = ""
    #     if show_match and "match_pct" in p:
    #         match_badge = f'<div class="match-badge">🎯 {p["match_pct"]}% cocok</div>'
    #     elif show_match and "match_count" in p and p["match_count"] > 0:
    #         match_badge = f'<div class="match-badge">🎯 {p["match_count"]} prioritas cocok</div>'

    #     price_badge = price_tier_label(p.get("price_tier", 2))
    #     rating = p.get("rating")
    #     rating_badge = f'<span class="rating-badge">⭐ {rating}</span>' if rating else ""

    #     html += f"""
    #     <div class="product-card">
    #         {match_badge}
    #         <div class="product-icon">{p['icon']}</div>
    #         <div class="product-cat">{p['cat']} · {p.get('breed', '')}</div>
    #         <div class="product-name">{p['name']}</div>
    #         <div class="product-brand">oleh {p.get('brand', 'Generik')}</div>
    #         <div class="product-desc">{p['desc']}</div>
    #         <div class="product-meta">
    #             <span class="price-badge">{price_badge}</span>
    #             {rating_badge}
    #         </div>
    #     </div>
    #     """
    for p in products:
        html += f"""
        <div class="product-card">
            <div class="product-icon">{p['icon']}</div>
            <div class="product-cat">{p['cat']} · {p.get('breed', '')}</div>
            <div class="product-name">{p['name']}</div>
            <div class="product-brand">oleh {p.get('brand', 'Generik')}</div>
            <div class="product-desc">{p['desc']}</div>
        </div>
         """
    html += "</div></div>"
    st.html(html)


# ─────────────────────────────────────────
# RENDER — CLASSIFICATION RESULT
# ─────────────────────────────────────────

def render_result(predictions, is_encyclopedia=False):
    if not predictions:
        st.error("Tidak ada hasil prediksi.")
        return

    top = predictions[0]
    breed = top["breed"]
    conf = top["confidence"]
    info = BREED_INFO.get(breed, {})
    conf_pct = int(conf * 100)

    if conf_pct >= 75:
        bar_color = "#6fcf97"
    elif conf_pct >= 50:
        bar_color = "#f2994a"
    else:
        bar_color = "#eb5757"

    result_card_html = f"""
    <div class="result-card">
      <div class="result-header">
        <div class="result-emoji">{info.get('emoji', '🐱')}</div>
        <div>
          <div class="result-label">
            {"Profil Ras Kucing" if is_encyclopedia else "Ras Terdeteksi"}
          </div>
          <div class="result-breed">{breed}</div>
        </div>
      </div>
      <div class="result-body">
    """

    if is_encyclopedia:
        result_card_html += """
        <div class="result-confidence" style="justify-content: flex-start; margin-bottom: 1.5rem;">
          <span class="hero-badge" style="margin-bottom: 0; padding: 0.35rem 0.85rem; border-color: rgba(200,169,110,0.35);">
            📖 Profil Ras Resmi
          </span>
        </div>
        """
    else:
        result_card_html += f"""
        <div class="result-confidence">
          <span style="font-size:0.8rem; color:var(--text3); font-family:'Space Mono',monospace; min-width:80px;">
            Confidence
          </span>
          <div class="conf-bar-wrap">
            <div class="conf-bar" style="width:{conf_pct}%; background:linear-gradient(90deg, {bar_color}, {bar_color}88);"></div>
          </div>
          <span class="conf-pct">{conf_pct}%</span>
        </div>
        """

    temp_key = info.get("temp_sensitivity", "normal")
    temp_meta = TEMP_INFO.get(temp_key, TEMP_INFO["normal"])

    result_card_html += f"""
        <p class="result-desc">{info.get('desc', '')}</p>
        <div class="stat-row">
          <div class="stat-pill">🌍 <strong>{info.get('origin', '—')}</strong></div>
          <div class="stat-pill">💬 <strong>{info.get('temperament', '—')}</strong></div>
          <div class="stat-pill">🪮 <strong>{info.get('coat', '—')}</strong></div>
          <div class="stat-pill">📏 <strong>{info.get('size', '—')}</strong></div>
          <div class="stat-pill">⏳ <strong>{info.get('lifespan', '—')}</strong></div>
          <div class="stat-pill">{temp_meta['label']}</div>
        </div>
    """

    if info.get("temp_note"):
        result_card_html += f"""
        <div style="background: {temp_meta['color']}14; border: 1px solid {temp_meta['color']}40;
                     border-radius: 12px; padding: 0.85rem 1.15rem; margin-bottom: 1rem;
                     color: var(--text2); font-size: 0.85rem; line-height: 1.6;
                     border-left: 4px solid {temp_meta['color']};">
            <strong style="color:{temp_meta['color']};">{temp_meta['label']}:</strong> {info['temp_note']}
        </div>
        """

    if is_encyclopedia and info.get("good_for"):
        result_card_html += f"""
        <div style="background: rgba(200,169,110,0.06); border: 1px solid rgba(200,169,110,0.2);
                     border-radius: 12px; padding: 0.85rem 1.15rem; margin-top: 0.5rem;
                     color: var(--text2); font-size: 0.85rem; line-height: 1.6;">
            <strong style="color:var(--accent2);">Cocok untuk:</strong> {info['good_for']}
        </div>
        """

    if not is_encyclopedia and conf_pct < 70:
        result_card_html += f"""
        <div style="background: rgba(235, 87, 87, 0.08); border: 1px solid rgba(235, 87, 87, 0.2);
                     border-radius: 12px; padding: 0.85rem 1.15rem; margin-top: 1.25rem;
                     color: var(--danger); font-size: 0.82rem; display: flex; align-items: center;
                     gap: 0.6rem; line-height: 1.45; border-left: 4px solid var(--danger);">
            <span style="font-size: 1.1rem;">⚠️</span>
            <div><strong>Akurasi Rendah ({conf_pct}%):</strong> Hasil prediksi di bawah 70% kemungkinan salah.
            Untuk hasil yang lebih akurat, silakan gunakan foto yang lebih terang, fokus, dan memperlihatkan
            kucing secara jelas.</div>
        </div>
        """

    result_card_html += "</div></div>"
    st.html(result_card_html)

    # TOP PREDICTIONS
    if not is_encyclopedia and len(predictions) > 1:
        st.html('<p class="section-heading">Prediksi Lain</p>')
        pred_html = ""
        for p in predictions[1:]:
            pct = int(p["confidence"] * 100)
            pred_html += f"""
            <div class="pred-row">
                <span class="pred-name">{p['breed']}</span>
                <div class="pred-bar-wrap"><div class="pred-bar" style="width:{pct}%"></div></div>
                <span class="pred-pct">{pct}%</span>
            </div>
            """
        st.html(f"""
            <div style="background:var(--bg2); border:1px solid var(--border); border-radius:var(--radius); padding:1rem 1.25rem;">
                {pred_html}
            </div>
        """)

    # PRODUCTS — pakai mesin rekomendasi berbobot (bukan cuma ras top-1)
    if is_encyclopedia:
        products = get_prediction_based_products(predictions, top_n=1, max_products=4)
        render_product_grid(
            products,
            f"Rekomendasi Produk untuk {breed}",
            "Dipilih khusus berdasarkan kebutuhan ras ini",
            show_match=False,
        )
    else:
        products = get_prediction_based_products(predictions, top_n=2, max_products=6)
        subtitle = "Digabung & dibobot dari beberapa ras teratas hasil deteksi" if len(products) and len({p['breed'] for p in products}) > 1 else "Dipilih khusus berdasarkan kebutuhan ras ini"
        render_product_grid(
            products,
            "Rekomendasi Produk untuk Kucingmu",
            subtitle,
            show_match=True,
        )


def run_prediction(model, model_loaded, img):
    if model_loaded:
        return predict(model, img, BREEDS)
    return fake_predict(BREEDS)


# ─────────────────────────────────────────
# TABS
# ─────────────────────────────────────────

def render_home():
    st.html(
        """
        <div class="home-grid">
          <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <div class="feature-title">Deteksi Ras</div>
            <div class="feature-desc">Upload foto atau ambil langsung dari kamera untuk klasifikasi ras dalam hitungan detik.</div>
          </div>
          <div class="feature-card">
            <div class="feature-icon">🛍️</div>
            <div class="feature-title">Rekomendasi Produk</div>
            <div class="feature-desc">Muncul otomatis setelah deteksi, digabung & dibobot dari beberapa ras teratas hasil klasifikasi.</div>
          </div>
          <div class="feature-card">
            <div class="feature-icon">📖</div>
            <div class="feature-title">Ensiklopedia Ras</div>
            <div class="feature-desc">Pelajari karakteristik lengkap dari 5 ras kucing populer.</div>
          </div>
        </div>
        """
    )

    st.html('<p class="section-heading">Ras yang Dikenali</p>')
    grid = '<div class="products-grid">'
    for b in BREEDS:
        info = BREED_INFO[b]
        temp_meta = TEMP_INFO.get(info.get("temp_sensitivity", "normal"), TEMP_INFO["normal"])
        grid += f"""
        <div class="product-card">
            <div class="product-icon">{info['emoji']}</div>
            <div class="product-cat">{info['origin']}</div>
            <div class="product-name">{b}</div>
            <div class="product-desc">{info['temperament']}</div>
            <div class="product-meta">
                <span class="price-badge" style="color:{temp_meta['color']};">{temp_meta['label']}</span>
            </div>
        </div>
        """
    grid += "</div>"
    st.html(grid)


def render_detect_tab(model, model_loaded):
    st.html(
        """
        <div class="camera-hint">
            🔍 &nbsp; <strong>Petunjuk:</strong> Pilih sumber foto di bawah, lalu pastikan wajah
            atau tubuh kucing terlihat jelas dengan pencahayaan yang cukup untuk hasil terbaik.
        </div>
        """
    )

    source = st.radio(
        "Sumber foto",
        options=["📁 Upload Foto", "📸 Live Kamera"],
        horizontal=True,
        label_visibility="collapsed",
    )

    img = None

    if source == "📁 Upload Foto":
        uploaded = st.file_uploader(
            "Upload gambar kucing", type=["jpg", "jpeg", "png", "webp"]
        )
        if uploaded:
            img = Image.open(uploaded).convert("RGB")
    else:
        camera_img = st.camera_input("Ambil Foto")
        if camera_img:
            img = Image.open(camera_img).convert("RGB")

    if img is not None:
        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown('<p class="section-heading">Foto</p>', unsafe_allow_html=True)
            st.image(img, width="stretch")

        with col2:
            st.markdown('<p class="section-heading">Analisis AI</p>', unsafe_allow_html=True)
            with st.spinner("Menganalisis..."):
                time.sleep(0.3)
                preds = run_prediction(model, model_loaded, img)
                render_result(preds)


def render_about():
    st.html(
        """
        <div class="about-card">
            <div class="products-title">Tentang Aplikasi</div>
            <p class="result-desc">
                Aplikasi ini menggunakan model <strong>ResNet-50</strong> yang telah dilatih 
                 untuk mengklasifikasikan 5 ras kucing: Bengal, Maine Coon,
                Persian, Siamese, dan Sphynx.
            </p>
            <p class="result-desc">
                Rekomendasi produk digabung dan dibobot dari beberapa ras teratas hasil klasifikasi
                sesuai tingkat keyakinan model — jadi saat model ragu antara dua ras, rekomendasi
                tetap relevan untuk keduanya, bukan hanya menembak satu ras.
            </p>
            <div class="stat-row">
                <div class="stat-pill">🧠 <strong>ResNet-50</strong></div>
                <div class="stat-pill">🐱 <strong>5 Ras</strong></div>
                <div class="stat-pill">🛍️ <strong>20+ Produk</strong></div>
            </div>
        </div>
        """
    )


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────

def main():
    st.html(
        """
        <div class="hero">
          <div class="hero-badge">✦ cat classifier • ResNet-50 • Deep Learning</div>
          <h1 class="hero-title">Kenali <em>Ras Kucingmu</em><br>dengan Kecerdasan AI</h1>
          <p class="hero-sub">
            Upload foto atau gunakan kamera langsung. Model ResNet-50 akan mengidentifikasi
            ras kucing kesayanganmu dalam hitungan detik.
          </p>
          <p class="hero-sub">
            AI ini hanya dapat mengenali ras kucing
            <span class="highlight-breed">Bengal, Maine Coon, Persian, Siamese, dan Sphynx</span>.
          </p>
          <div class="hero-divider"></div>
        </div>
        """
    )

    model, model_loaded = get_model()

    if not model_loaded:
        st.warning(
            f"""
            ⚠️ Model gagal dimuat.

            Pastikan file **{MODEL_PATH}** berada di root project.
            """
        )

    PAGES = [
        ("beranda", "🏠 Beranda"),
        ("deteksi", "🔍 Deteksi Ras"),
        ("ensiklopedia", "📖 Ensiklopedia Ras"),
        ("tentang", "ℹ️ Tentang"),
    ]
    page_keys = {k for k, _ in PAGES}

    if "page" not in st.session_state:
        qp_page = st.query_params.get("page", "beranda")
        st.session_state.page = qp_page if qp_page in page_keys else "beranda"

    def _go_to(key):
        st.session_state.page = key
        st.query_params["page"] = key
        st.rerun()

    # Navbar horizontal — dipakai di desktop (disembunyikan lewat CSS di layar HP)
    with st.container(key="navbar-top"):
        nav_cols = st.columns(len(PAGES))
        for (key, label), col in zip(PAGES, nav_cols):
            with col:
                is_active = st.session_state.page == key
                if st.button(
                    label,
                    key=f"nav_top_{key}",
                    type="primary" if is_active else "secondary",
                    use_container_width=True,
                ):
                    _go_to(key)

    # Drawer mobile buatan sendiri — checkbox + CSS :has(), tidak pakai st.sidebar
    st.html(
        """
        <input type="checkbox" id="mobile-nav-toggle" class="mobile-nav-toggle-input">
        <label for="mobile-nav-toggle" class="mobile-nav-toggle-btn" aria-label="Buka menu navigasi">☰</label>
        <label for="mobile-nav-toggle" class="mobile-nav-overlay"></label>
        """
    )

    with st.container(key="navbar-mobile"):
        st.html(
            """
            <div class="sidebar-brand">
                <span class="sidebar-brand-emoji">🐱</span>
                <span class="sidebar-brand-text"Cat Classifier</span>
                <label for="mobile-nav-toggle" class="mobile-nav-close" aria-label="Tutup menu">✕</label>
            </div>
            """
        )
        for key, label in PAGES:
            is_active = st.session_state.page == key
            if st.button(
                label,
                key=f"nav_mobile_{key}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                _go_to(key)

    current_page = st.session_state.page

    if current_page == "beranda":
        render_home()

    # ==================================================
    # HALAMAN DETEKSI RAS (upload + kamera, pilih sumber)
    # ==================================================
    elif current_page == "deteksi":
        render_detect_tab(model, model_loaded)

    # ==================================================
    # HALAMAN ENSIKLOPEDIA RAS
    # ==================================================
    elif current_page == "ensiklopedia":
        st.markdown('<p class="section-heading">Eksplorasi Ras Kucing</p>', unsafe_allow_html=True)

        selected_breed = st.selectbox(
            "Pilih Ras Kucing untuk dipelajari:",
            options=BREEDS,
            index=0,
            key="breed_encyclopedia_select",
        )

        if selected_breed:
            render_result([{"breed": selected_breed, "confidence": 1.0}], is_encyclopedia=True)

    # ==================================================
    # HALAMAN TENTANG
    # ==================================================
    elif current_page == "tentang":
        render_about()

    st.html(
        """
        <div style="text-align:center; padding:3rem 0 1rem; color:var(--text3); font-size:0.78rem;">
        Fernando Nicholas ✦ catclassifier
        </div>
        """
    )


if __name__ == "__main__":
    main()
