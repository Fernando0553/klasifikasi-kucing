# Klasifikasi Ras Kucing — ResNet50

## Cara menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

Pastikan `kucing.pth` berada di folder yang sama dengan `app.py` (sudah disertakan di paket ini).

## Struktur file

- `app.py` — aplikasi utama Streamlit, navigasi tampil bergantian sesuai lebar layar (CSS media query, ≥769px = desktop):

  Keduanya mengganti halaman lewat `st.session_state` + `st.query_params` yang sama, jadi URL ikut berubah (`?page=...`).
  Halaman: 🏠 Beranda · 🔍 Deteksi Ras (upload + kamera, pilih sumber) · 📖 Ensiklopedia Ras · ℹ️ Tentang

- `data.py` — data ras kucing (termasuk `temp_sensitivity` & `temp_note` untuk catatan perawatan suhu) & katalog produk (dengan `brand`, `price_tier`, `rating`, `tags`)
- `recommender.py` — mesin rekomendasi: `get_prediction_based_products()` menggabungkan & membobot produk dari beberapa ras teratas sesuai confidence hasil klasifikasi (bukan hanya ras top-1)
- `assets/style.css` — tema visual (dark, gold accent): navbar pill kustom, badge merek/harga/rating produk, kotak catatan suhu, grid fitur beranda, kartu "Tentang"
