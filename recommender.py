"""
Mesin Rekomendasi Produk
─────────────────────────
get_prediction_based_products(predictions, ...)
   Dipakai setelah klasifikasi foto/kamera. Alih-alih hanya mengambil
   produk dari ras dengan confidence tertinggi, produk digabung dari
   beberapa ras teratas dan diberi bobot sesuai confidence-nya. Jadi
   kalau model ragu antara 2 ras (mis. 55% vs 40%), rekomendasi tetap
   relevan untuk keduanya, bukan cuma menembak satu ras.
"""

from data import PRODUCTS


def get_prediction_based_products(predictions, top_n=2, max_products=6, min_share=0.12):
    """Gabungkan katalog produk dari beberapa ras teratas, dibobot confidence.

    - Ras dengan confidence di bawah `min_share` diabaikan (terlalu kecil
      untuk dianggap relevan) kecuali hanya ada 1 prediksi sama sekali.
    - Skor tiap produk = bobot_ras (confidence ternormalisasi) * rating produk.
    - Produk yang sama tapi relevan di 2 ras (kebetulan nama sama) tetap
      dihitung terpisah karena konteks rasnya berbeda.
    """
    if not predictions:
        return []

    candidates = [p for p in predictions[:top_n] if p["confidence"] >= min_share]
    if not candidates:
        candidates = predictions[:1]

    total_conf = sum(p["confidence"] for p in candidates) or 1.0

    scored = []
    for p in candidates:
        breed = p["breed"]
        weight = p["confidence"] / total_conf
        for prod in PRODUCTS.get(breed, []):
            match_score = weight * prod.get("rating", 4.5)
            scored.append({
                **prod,
                "breed": breed,
                "match_pct": round(weight * 100),
                "match_score": match_score,
            })

    scored.sort(key=lambda x: x["match_score"], reverse=True)
    return scored[:max_products]


def price_tier_label(tier):
    return {1: "💰 Hemat", 2: "💰💰 Menengah", 3: "💰💰💰 Premium"}.get(tier, "—")
