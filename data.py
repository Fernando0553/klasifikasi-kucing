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
        "desc": "Bengal merupakan ras kucing yang berasal dari Amerika Serikat hasil persilangan Asian Leopard Cat dengan kucing domestik. Ras ini memiliki ciri khas berupa pola bulu spotted atau rosetted menyerupai macan tutul, tubuh atletis, dan otot yang kuat. Bengal dikenal sangat aktif, cerdas, energik, serta gemar bermain dan memanjat.",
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
        "desc": "Maine Coon merupakan salah satu ras kucing domestik terbesar yang berasal dari negara bagian Maine, Amerika Serikat. Ciri khasnya adalah tubuh besar, bulu panjang dan lebat, telinga berjumbai (lynx tips), serta ekor panjang dan mengembang. Ras ini dikenal ramah, cerdas, dan mudah beradaptasi.",
        "origin": "Maine, Amerika Serikat",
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
        "desc": "Persian merupakan salah satu ras kucing tertua yang berasal dari wilayah Persia (Iran). Ras ini memiliki ciri khas berupa bulu panjang dan lebat, wajah datar (brachycephalic), hidung pesek, serta mata yang besar dan bulat. Persian dikenal memiliki sifat tenang, lembut, dan penyayang.",
        "origin": "Persia (Iran)",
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
        "desc": "Siamese merupakan ras kucing yang berasal dari Thailand. Ras ini memiliki ciri khas tubuh ramping, mata berwarna biru, telinga besar, serta pola warna point pada wajah, telinga, kaki, dan ekor. Siamese dikenal sangat vokal, cerdas, aktif, dan senang berinteraksi dengan manusia.",
        "origin": "Thailand",
        "temperament": "Sosial, Vokal, Penasaran",
        "coat": "Pendek, Point-Colored",
        "size": "Sedang",
        "lifespan": "12–20 tahun",
        "activity_level": 4,
        "grooming_level": 2,
        "good_for": "Pemilik yang senang interaksi intens & kucing yang 'ngobrol' banyak.",
        "temp_sensitivity": "dingin",
        "temp_note": "Bulunya tipis sehingga kurang tahan suhu dingin. Hindari ruangan ber-AC terlalu dingin tanpa tempat berjemur.",
    },

    "Sphynx": {
        "emoji": "🔮",
        "desc": "Sphynx merupakan ras kucing yang berasal dari Kanada akibat mutasi genetik alami. Ciri khasnya adalah tubuh yang hampir tidak memiliki bulu, kulit berlipat, telinga besar, serta tubuh yang terasa hangat saat disentuh. Sphynx dikenal ramah, penyayang, aktif, dan senang menjadi pusat perhatian.",
        "origin": "Kanada",
        "temperament": "Ekstrovert, Ramah, Suka Perhatian",
        "coat": "Hampir Tanpa Bulu",
        "size": "Sedang",
        "lifespan": "8–14 tahun",
        "activity_level": 4,
        "grooming_level": 3,
        "good_for": "Pemilik yang tidak masalah dengan perawatan kulit rutin & suhu ruangan hangat.",
        "temp_sensitivity": "dingin",
        "temp_note": "Tanpa bulu, Sphynx sangat mudah kedinginan dan sensitif terhadap sinar matahari langsung. Jauhkan dari AC/kipas langsung, sediakan sweater atau selimut hangat bila diperlukan.",
    },
}

# Setiap produk memiliki:
#   brand      : merek produk
#   price_tier : 1 = Hemat, 2 = Menengah, 3 = Premium
#   rating     : 4.0 - 5.0 (kepuasan rata-rata)
#   tags       : kategori kebutuhan produk
PRODUCTS = {
    "Bengal": [
        {"icon": "🐟", "cat": "Nutrisi", "name": "Royal Canin Bengal Adult", "brand": "Royal Canin", "desc": "Protein tinggi untuk Bengal yang aktif", "price_tier": 3, "rating": 4.9, "tags": ["nutrisi"]},
        {"icon": "🎾", "cat": "Mainan", "name": "Interactive Ball Toy", "brand": "Catit", "desc": "Melatih insting berburu dan menjaga aktivitas", "price_tier": 2, "rating": 4.8, "tags": ["mainan"]},
        {"icon": "🧣", "cat": "Aksesoris", "name": "Flower Water Fountain", "brand": "Catit", "desc": "Bengal menyukai air yang mengalir", "price_tier": 2, "rating": 4.8, "tags": ["aksesoris"]},
        {"icon": "🛁", "cat": "Grooming", "name": "Cat Shampoo Aloe Vera", "brand": "Bioline", "desc": "Menjaga kebersihan kulit dan bulu", "price_tier": 1, "rating": 4.7, "tags": ["grooming"]}
    ],

    "Maine Coon": [
        {"icon": "🍖", "cat": "Nutrisi", "name": "Maine Coon Adult", "brand": "Royal Canin", "desc": "Dirancang khusus untuk Maine Coon", "price_tier": 3, "rating": 4.9, "tags": ["nutrisi"]},
        {"icon": "🏠", "cat": "Furniture", "name": "XXL Cat Tree", "brand": "M-Pets", "desc": "Menopang tubuh besar Maine Coon", "price_tier": 3, "rating": 4.8, "tags": ["furniture"]},
        {"icon": "🧴", "cat": "Grooming", "name": "Deshedding Brush", "brand": "Furminator", "desc": "Mengurangi bulu rontok", "price_tier": 2, "rating": 4.8, "tags": ["grooming"]},
        {"icon": "🛏️", "cat": "Aksesoris", "name": "XL Cat Bed", "brand": "Trixie", "desc": "Tempat tidur nyaman berukuran besar", "price_tier": 2, "rating": 4.7, "tags": ["aksesoris"]}
    ],

    "Persian": [
        {"icon": "🥣", "cat": "Nutrisi", "name": "Persian Adult", "brand": "Royal Canin", "desc": "Membantu mengurangi hairball", "price_tier": 3, "rating": 4.9, "tags": ["nutrisi"]},
        {"icon": "🧴", "cat": "Grooming", "name": "Slicker Brush", "brand": "Hartz", "desc": "Merapikan bulu panjang Persia", "price_tier": 2, "rating": 4.7, "tags": ["grooming"]},
        {"icon": "🧴", "cat": "Grooming", "name": "Cat Shampoo Long Hair", "brand": "Bioline", "desc": "Menjaga bulu tetap lembut dan wangi", "price_tier": 1, "rating": 4.6, "tags": ["grooming"]},
        {"icon": "🛋️", "cat": "Furniture", "name": "Soft Cat Bed", "brand": "M-Pets", "desc": "Tempat istirahat nyaman untuk Persia", "price_tier": 2, "rating": 4.7, "tags": ["furniture"]}
    ],

    "Siamese": [
        {"icon": "🍗", "cat": "Nutrisi", "name": "Indoor Adult", "brand": "Pro Plan", "desc": "Menjaga berat badan ideal Siamese", "price_tier": 3, "rating": 4.8, "tags": ["nutrisi"]},
        {"icon": "😺", "cat": "Mainan", "name": "Feather Wand Toy", "brand": "Trixie", "desc": "Melatih insting berburu dan mengurangi bosan", "price_tier": 1, "rating": 4.8, "tags": ["mainan"]},
        {"icon": "😺", "cat": "Mainan", "name": "Cat Tunnel", "brand": "M-Pets", "desc": "Tempat bermain favorit kucing aktif", "price_tier": 2, "rating": 4.7, "tags": ["mainan"]},
        {"icon": "🧸", "cat": "Aksesoris", "name": "Hanging Hammock", "brand": "Catit", "desc": "Tempat bersantai setelah bermain", "price_tier": 2, "rating": 4.6, "tags": ["aksesoris"]}
    ],

    "Sphynx": [
        {"icon": "🍖", "cat": "Nutrisi", "name": "Royal Canin Anallergenic", "brand": "Royal Canin", "desc": "Memenuhi kebutuhan energi Sphynx", "price_tier": 3, "rating": 4.8, "tags": ["nutrisi"]},
        {"icon": "🧴", "cat": "Grooming", "name": "Hypoallergenic Cat Shampoo", "brand": "Virbac", "desc": "Membersihkan kulit sensitif tanpa iritasi", "price_tier": 2, "rating": 4.8, "tags": ["grooming"]},
        {"icon": "🧣", "cat": "Aksesoris", "name": "Cat Sweater", "brand": "Pet Pretty", "desc": "Menjaga tubuh tetap hangat", "price_tier": 1, "rating": 4.7, "tags": ["aksesoris"]},
        {"icon": "🔥", "cat": "Furniture", "name": "Warm Cat Bed", "brand": "Trixie", "desc": "Memberikan kehangatan saat beristirahat", "price_tier": 2, "rating": 4.7, "tags": ["furniture"]}
    ],
}
