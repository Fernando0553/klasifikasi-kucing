# ─────────────────────────────────────────
# DATA — Breeds, Descriptions, Products
# ─────────────────────────────────────────

BREEDS = [
    "Bengal",
    "Maine Coon",
    "Persian",
    "Siamese",
    "Sphynx",
]

# Tag kategori dipakai untuk metadata produk
# grooming | nutrisi | mainan | aksesoris | kesehatan | furniture
TAG_LABELS = {
    "grooming": "🪮 Perawatan Bulu",
    "nutrisi": "🍽️ Nutrisi",
    "mainan": "🧩 Mainan & Aktivitas",
    "aksesoris": "🎒 Aksesoris",
    "kesehatan": "💊 Kesehatan",
    "furniture": "🏠 Furniture",
}

# Label & warna untuk sensitivitas suhu (dipakai app.py utk kotak peringatan)
TEMP_INFO = {
    "dingin": {
        "label": "🥶 Sensitif Suhu Dingin",
        "color": "#56ccf2",
    },
    "panas": {
        "label": "🥵 Sensitif Suhu Panas",
        "color": "#eb5757",
    },
    "normal": {
        "label": "🌤️ Adaptif Segala Suhu",
        "color": "#6fcf97",
    },
}

BREED_INFO = {
    "Bengal": {
        "emoji": "🐆",
        "desc": "Bengal memiliki pola bulu menyerupai macan tutul kecil. Sangat aktif, energik, dan suka bermain.",
        "origin": "Amerika Serikat",
        "temperament": "Aktif, Cerdas, Suka Bermain",
        "coat": "Pendek, Spotted/Rosetted",
        "size": "Sedang–Besar",
        "lifespan": "12–16 tahun",
        "activity_level": 5,
        "grooming_level": 2,
        "good_for": "Pemilik aktif yang punya waktu bermain & stimulasi mental setiap hari.",
        "temp_sensitivity": "normal",
        "temp_note": "Bulu pendeknya cukup adaptif, tapi tetap sediakan tempat teduh saat cuaca sangat panas dan hindari kandang tanpa sirkulasi udara.",
    },
    "Maine Coon": {
        "emoji": "🦋",
        "desc": "Maine Coon adalah salah satu ras kucing terbesar di dunia dengan bulu tebal dan kepribadian yang ramah.",
        "origin": "Amerika Serikat",
        "temperament": "Ramah, Cerdas, Lucu",
        "coat": "Panjang, Tebal",
        "size": "Besar",
        "lifespan": "12–15 tahun",
        "activity_level": 3,
        "grooming_level": 4,
        "good_for": "Keluarga yang ingin kucing besar, ramah, dan cocok untuk rumah dengan banyak ruang.",
        "temp_sensitivity": "panas",
        "temp_note": "Bulu tebalnya dibuat untuk iklim dingin, jadi rawan kepanasan di cuaca tropis/lembap. Sediakan ruangan sejuk dan air minum yang cukup, hindari paparan matahari langsung terlalu lama.",
    },
    "Persian": {
        "emoji": "👑",
        "desc": "Persian dikenal dengan bulu panjang mewah dan wajah datar yang khas. Sifatnya tenang dan penyayang.",
        "origin": "Iran",
        "temperament": "Tenang, Penyayang, Kalem",
        "coat": "Panjang, Lebat",
        "size": "Sedang",
        "lifespan": "10–17 tahun",
        "activity_level": 1,
        "grooming_level": 5,
        "good_for": "Pemilik rumahan yang siap rutin menyisir bulu & mengutamakan kucing kalem.",
        "temp_sensitivity": "panas",
        "temp_note": "Bulu lebat + wajah datar (brachycephalic) membuatnya sulit membuang panas tubuh dan rentan heatstroke. Jaga ruangan tetap sejuk (idealnya ber-AC) saat suhu tinggi.",
    },
    "Siamese": {
        "emoji": "🗣️",
        "desc": "Siamese terkenal sangat vokal dan suka berinteraksi dengan manusia. Memiliki mata biru yang khas.",
        "origin": "Thailand",
        "temperament": "Sosial, Vokal, Penasaran",
        "coat": "Pendek, Point-Colored",
        "size": "Sedang",
        "lifespan": "12–20 tahun",
        "activity_level": 4,
        "grooming_level": 2,
        "good_for": "Pemilik yang senang interaksi intens & kucing yang 'ngobrol' banyak.",
        "temp_sensitivity": "dingin",
        "temp_note": "Bulunya tipis sehingga kurang tahan suhu dingin — warna 'point' pada wajah/kaki/ekor juga bisa menggelap saat kedinginan. Hindari ruangan ber-AC terlalu dingin tanpa tempat berjemur.",
    },
    "Sphynx": {
        "emoji": "🔮",
        "desc": "Sphynx dikenal sebagai kucing tanpa bulu dengan tubuh hangat dan sifat yang sangat penyayang.",
        "origin": "Kanada",
        "temperament": "Ekstrovert, Ramah, Suka Perhatian",
        "coat": "Tanpa Bulu",
        "size": "Sedang",
        "lifespan": "9–15 tahun",
        "activity_level": 4,
        "grooming_level": 3,
        "good_for": "Pemilik yang tidak masalah dengan perawatan kulit rutin & suhu ruangan hangat.",
        "temp_sensitivity": "dingin",
        "temp_note": "Tanpa bulu sama sekali, jadi sangat mudah kedinginan dan bisa hipotermia. Jauhkan dari AC/kipas langsung, sediakan sweater dan selimut hangat, terutama malam hari.",
    },
}

# Setiap produk memiliki:
#   brand      : merek produk
#   price_tier : 1 = Hemat, 2 = Menengah, 3 = Premium
#   rating     : 4.0 - 5.0 (kepuasan rata-rata)
#   tags       : kategori kebutuhan produk
PRODUCTS = {
    "Bengal": [
        {"icon": "💧", "cat": "Aksesoris", "name": "Pet Water Fountain", "brand": "Catit", "desc": "Bengal menyukai air mengalir", "price_tier": 2, "rating": 4.6, "tags": ["aksesoris"]},
        {"icon": "🧩", "cat": "Mainan", "name": "Interactive Laser Toy", "brand": "PetSafe", "desc": "Menyalurkan energi tinggi Bengal", "price_tier": 1, "rating": 4.7, "tags": ["mainan"]},
        {"icon": "🐟", "cat": "Nutrisi", "name": "Premium Salmon Wet Food", "brand": "Royal Canin", "desc": "Protein tinggi untuk Bengal aktif", "price_tier": 3, "rating": 4.8, "tags": ["nutrisi"]},
        {"icon": "🛁", "cat": "Grooming", "name": "Rubber Brush", "brand": "FURminator", "desc": "Menjaga kilau bulu Bengal", "price_tier": 1, "rating": 4.4, "tags": ["grooming"]},
    ],
    "Maine Coon": [
        {"icon": "🏰", "cat": "Furniture", "name": "XXL Cat Tree", "brand": "PawHut", "desc": "Cocok untuk ukuran tubuh besar", "price_tier": 3, "rating": 4.7, "tags": ["furniture"]},
        {"icon": "✨", "cat": "Grooming", "name": "Long Hair Brush", "brand": "FURminator", "desc": "Merawat bulu panjang Maine Coon", "price_tier": 2, "rating": 4.6, "tags": ["grooming"]},
        {"icon": "📦", "cat": "Aksesoris", "name": "Extra Large Litter Box", "brand": "Catit", "desc": "Ukuran sesuai tubuh besar", "price_tier": 2, "rating": 4.5, "tags": ["aksesoris"]},
        {"icon": "💪", "cat": "Nutrisi", "name": "Large Breed Formula", "brand": "Royal Canin", "desc": "Mendukung pertumbuhan optimal", "price_tier": 2, "rating": 4.6, "tags": ["nutrisi"]},
    ],
    "Persian": [
        {"icon": "👑", "cat": "Grooming", "name": "Fine Tooth Comb", "brand": "Hertzko", "desc": "Mengurangi kusut pada bulu panjang", "price_tier": 1, "rating": 4.5, "tags": ["grooming"]},
        {"icon": "💎", "cat": "Grooming", "name": "Tear Stain Wipes", "brand": "Burt's Bees", "desc": "Membersihkan area mata", "price_tier": 1, "rating": 4.4, "tags": ["grooming", "kesehatan"]},
        {"icon": "🛋️", "cat": "Furniture", "name": "Luxury Cat Sofa", "brand": "PetFusion", "desc": "Nyaman untuk istirahat", "price_tier": 3, "rating": 4.7, "tags": ["furniture"]},
        {"icon": "🌾", "cat": "Nutrisi", "name": "Hairball Control Formula", "brand": "Royal Canin", "desc": "Mengurangi hairball", "price_tier": 2, "rating": 4.6, "tags": ["nutrisi", "kesehatan"]},
    ],
    "Siamese": [
        {"icon": "🗣️", "cat": "Mainan", "name": "Interactive Talking Toy", "brand": "PetSafe", "desc": "Teman bermain si vokal", "price_tier": 2, "rating": 4.5, "tags": ["mainan"]},
        {"icon": "🌡️", "cat": "Aksesoris", "name": "Window Perch", "brand": "K&H Pet Products", "desc": "Tempat favorit berjemur", "price_tier": 1, "rating": 4.6, "tags": ["aksesoris"]},
        {"icon": "🎯", "cat": "Mainan", "name": "Feather Teaser", "brand": "Cat Dancer", "desc": "Melatih insting berburu", "price_tier": 1, "rating": 4.7, "tags": ["mainan"]},
        {"icon": "🥢", "cat": "Nutrisi", "name": "Lean Protein Formula", "brand": "Orijen", "desc": "Menjaga tubuh tetap ramping", "price_tier": 2, "rating": 4.5, "tags": ["nutrisi"]},
    ],
    "Sphynx": [
        {"icon": "🧴", "cat": "Grooming", "name": "Hypoallergenic Wipes", "brand": "Vetericyn", "desc": "Membersihkan kulit tanpa iritasi", "price_tier": 2, "rating": 4.6, "tags": ["grooming", "kesehatan"]},
        {"icon": "🧣", "cat": "Aksesoris", "name": "Cat Sweater", "brand": "Catit", "desc": "Menjaga tubuh tetap hangat", "price_tier": 1, "rating": 4.5, "tags": ["aksesoris"]},
        {"icon": "☀️", "cat": "Aksesoris", "name": "Heated Blanket", "brand": "K&H Pet Products", "desc": "Memberikan kehangatan ekstra", "price_tier": 2, "rating": 4.6, "tags": ["aksesoris"]},
        {"icon": "💊", "cat": "Kesehatan", "name": "Heart Health Supplement", "brand": "Zesty Paws", "desc": "Mendukung kesehatan jantung", "price_tier": 3, "rating": 4.7, "tags": ["kesehatan"]},
    ],
}
