# =====================================
# BLUE OCEAN - FULL IMPROVED VERSION
# =====================================

import streamlit as st
import sqlite3
from datetime import datetime
import pandas as pd
import time
from PIL import Image

from bmkg_service import get_weather_data


# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="Blue Ocean",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# CUSTOM CSS
# =====================================
st.markdown("""
<style>

/* =========================
MAIN BACKGROUND
========================= */
.main{

    background:
    linear-gradient(
        135deg,
        #caf0f8,
        #90e0ef,
        #48cae4,
        #0096c7
    );
}


/* =========================
SIDEBAR
========================= */
section[data-testid="stSidebar"]{

    background:
    linear-gradient(
        180deg,
        #001f3f 0%,
        #003566 20%,
        #005f73 45%,
        #0a9396 70%,
        #94d2bd 100%
    );

    border-right:
    3px solid rgba(255,255,255,0.2);

    box-shadow:
    5px 0 20px rgba(0,0,0,0.3);
}


/* =========================
SIDEBAR TEXT
========================= */
section[data-testid="stSidebar"] *{
    color:white !important;
}


/* =========================
TEXT
========================= */
h1,h2,h3,h4,p,label{
    color:#0f172a !important;
    font-weight:bold;
}


/* =========================
HERO SECTION
========================= */
.hero-section{

    background:
    linear-gradient(
        rgba(0, 20, 40, 0.55),
        rgba(0, 80, 120, 0.45)
    ),

    url("https://images.unsplash.com/photo-1507525428034-b723cf961d3e");

    background-size: cover;

    background-position: center;

    padding: 60px;

    border-radius: 30px;

    box-shadow:
    0 10px 30px rgba(0,0,0,0.25);

    margin-bottom: 30px;

    color: white !important;
}


/* =========================
HERO TEXT
========================= */
.hero-section h1,
.hero-section h2,
.hero-section h3,
.hero-section p{

    color:white !important;
}


/* =========================
LOGO CENTER
========================= */
.logo-center{

    display:flex;

    justify-content:center;

    margin-bottom:20px;
}


/* =========================
SELECTBOX
========================= */
div[data-baseweb="select"]{

    background:white;

    border-radius:15px;

    border:2px solid #38bdf8;

    padding:2px;
}


/* =========================
BUTTON
========================= */
.stButton button{

    width:100%;

    height:55px;

    border-radius:15px;

    background:
    linear-gradient(
        90deg,
        #0077b6,
        #00b4d8
    );

    color:white;

    font-size:18px;

    font-weight:bold;

    border:none;

    transition:0.3s;
}


.stButton button:hover{

    transform:scale(1.02);

    box-shadow:
    0 8px 20px rgba(0,0,0,0.2);
}


/* =========================
METRIC CARD
========================= */
div[data-testid="metric-container"]{

    background:white;

    border-radius:20px;

    padding:20px;

    border-left:8px solid #0096c7;

    box-shadow:
    0 5px 15px rgba(0,0,0,0.15);
}


/* =========================
ALERT
========================= */
div[data-testid="stAlert"]{

    border-radius:15px;
}


/* =========================
DATAFRAME
========================= */
div[data-testid="stDataFrame"]{

    background:white;

    border-radius:15px;

    padding:10px;
}


/* =========================
CUSTOM CARD
========================= */
.custom-card{

    background:rgba(255,255,255,0.88);

    padding:25px;

    border-radius:25px;

    backdrop-filter:blur(10px);

    box-shadow:
    0 10px 25px rgba(0,0,0,0.15);

    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# DATABASE
# =====================================
db = sqlite3.connect(
    "wilayah_indonesia.db",
    check_same_thread=False
)

cursor = db.cursor()


# =====================================
# SESSION
# =====================================
if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# =====================================
# AI LOGIC
# =====================================
def classify(value, low, medium):

    if value < low:
        return "RENDAH"

    elif value < medium:
        return "SEDANG"

    return "TINGGI"



def inference(wind, wave, rain):

    score = 0

    for item in [wind, wave, rain]:

        if item == "SEDANG":
            score += 1

        elif item == "TINGGI":
            score += 2

    if score <= 1:
        return "AMAN"

    elif score <= 3:
        return "WASPADA"

    return "TIDAK AMAN"



# =====================================
# SIDEBAR
# =====================================
st.sidebar.markdown("""
# 🌊 BLUE OCEAN

### Smart Fisherman AI
""")

menu = st.sidebar.radio(
    "📌 MENU",
    [
        "🏠 Beranda",
        "🌦 Analisis Cuaca",
        "📊 Statistik",
        "📖 Keselamatan",
        "📜 Riwayat",
        "ℹ Tentang"
    ]
)


# =====================================
# BERANDA
# =====================================
if menu == "🏠 Beranda":

    # =========================
    # LOGO
    # =========================
    st.markdown(
        '<div class="logo-center">',
        unsafe_allow_html=True
    )

    logo = Image.open("logo.png")

    st.image(
        logo,
        width=180
    )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )


    # =========================
    # HERO SECTION
    # =========================
    st.markdown("""
    <div class="hero-section">

    <h1>🌊 BLUE OCEAN</h1>

    <h3>Smart Fisherman AI Indonesia</h3>

    <p>
    Sistem prediksi cuaca laut berbasis
    Artificial Intelligence untuk membantu
    nelayan Indonesia memantau kondisi
    laut secara lebih aman dan modern.
    </p>

    </div>
    """, unsafe_allow_html=True)


    # =========================
    # METRIC
    # =========================
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🌍 Provinsi",
        "38"
    )

    col2.metric(
        "🏙 Kabupaten",
        "500+"
    )

    col3.metric(
        "🏡 Desa",
        "80.000+"
    )


    # =========================
    # INFO
    # =========================
    st.success("""
    🌊 Pantau kondisi laut dan keamanan
    melaut secara real-time bersama
    Blue Ocean AI.
    """)


    # =========================
    # FITUR
    # =========================
    st.markdown("""
    <div class="custom-card">

    <h2>🌊 Fitur Utama Blue Ocean</h2>

    <p>
    Klik setiap fitur untuk melihat penjelasan.
    </p>

    </div>
    """, unsafe_allow_html=True)


    with st.expander("✦ Analisis Cuaca Laut"):

        st.write("""
        Fitur ini digunakan untuk menganalisis
        kondisi cuaca laut berdasarkan lokasi
        yang dipilih pengguna.

        Sistem akan menampilkan:
        - kondisi cuaca
        - suhu
        - kecepatan angin
        - tinggi gelombang
        - kelembapan
        """)


    with st.expander("✦ AI Smart Prediction"):

        st.write("""
        Sistem Artificial Intelligence akan
        memproses data cuaca dan menentukan
        apakah kondisi laut aman atau tidak
        untuk aktivitas melaut.
        """)


    with st.expander("✦ Statistik Interaktif"):

        st.write("""
        Menampilkan grafik statistik kondisi
        cuaca seperti:
        - angin
        - gelombang
        - kelembapan
        dalam bentuk visual interaktif.
        """)


    with st.expander("✦ Riwayat Analisis"):

        st.write("""
        Menyimpan hasil analisis sebelumnya
        sehingga pengguna dapat melihat
        histori kondisi cuaca yang pernah
        dianalisis.
        """)


    with st.expander("✦ Rekomendasi Melaut"):

        st.write("""
        Sistem memberikan rekomendasi otomatis
        apakah nelayan disarankan untuk
        melaut atau menunda perjalanan.
        """)


    with st.expander("✦ Monitoring Cuaca"):

        st.write("""
        Memantau kondisi cuaca laut untuk
        membantu meningkatkan keselamatan
        nelayan Indonesia.
        """)


# =====================================
# ANALISIS CUACA
# =====================================
elif menu == "🌦 Analisis Cuaca":

    st.title("🌦 Analisis Cuaca Laut")

    with st.expander(
        "📍 Pilih Lokasi",
        expanded=True
    ):

        # =========================
        # PROVINSI
        # =========================
        cursor.execute("""
            SELECT id,nama
            FROM provinsi
            ORDER BY nama
        """)

        provinces = cursor.fetchall()

        selected_province = st.selectbox(
            "🌍 Pilih Provinsi",
            [p[1] for p in provinces]
        )

        province_id = next(
            p[0]
            for p in provinces
            if p[1] == selected_province
        )


        # =========================
        # KABUPATEN
        # =========================
        cursor.execute("""
            SELECT id,nama
            FROM kabupaten
            WHERE provinsi_id=?
            ORDER BY nama
        """, (province_id,))

        districts = cursor.fetchall()

        selected_district = st.selectbox(
            "🏙 Pilih Kabupaten",
            [d[1] for d in districts]
        )

        district_id = next(
            d[0]
            for d in districts
            if d[1] == selected_district
        )


        # =========================
        # DESA
        # =========================
        cursor.execute("""
            SELECT id,nama
            FROM desa
            WHERE kabupaten_id=?
            ORDER BY nama
        """, (district_id,))

        villages = cursor.fetchall()

        selected_village = st.selectbox(
            "🏡 Pilih Desa",
            [v[1] for v in villages]
        )

        village_id = next(
            v[0]
            for v in villages
            if v[1] == selected_village
        )


    # =========================
    # BUTTON ANALISIS
    # =========================
    if st.button("🔍 Analisis Sekarang"):

        with st.spinner(
            "🌊 AI sedang menganalisis kondisi laut..."
        ):

            time.sleep(1)

            weather = get_weather_data(
                village_id
            )

            wind = classify(
                weather["wind"],
                10,
                20
            )

            wave = classify(
                weather["wave"],
                1,
                2
            )

            rain = classify(
                weather["rain"],
                60,
                85
            )

            status = inference(
                wind,
                wave,
                rain
            )

            recommendation = ""

            if status == "AMAN":

                recommendation = (
                    "Nelayan dapat melaut "
                    "dengan kondisi aman."
                )

            elif status == "WASPADA":

                recommendation = (
                    "Harap berhati-hati "
                    "saat melaut."
                )

            else:

                recommendation = (
                    "Tidak disarankan "
                    "untuk melaut."
                )

            result = {

                "province":
                    selected_province,

                "district":
                    selected_district,

                "village":
                    selected_village,

                "weather":
                    weather,

                "status":
                    status,

                "recommendation":
                    recommendation,

                "time":
                    datetime.now()
            }

            st.session_state.last_result = result

            st.session_state.history.append({

                "Waktu":
                    str(datetime.now()),

                "Lokasi":
                    selected_village,

                "Status":
                    status
            })


    # =========================
    # HASIL ANALISIS
    # =========================
    if st.session_state.last_result:

        result = st.session_state.last_result

        weather = result["weather"]

        status = result["status"]

        st.divider()

        st.success(
            f"""
            📍
            {result['province']}
            >
            {result['district']}
            >
            {result['village']}
            """
        )

        st.info(
            f"""
            ☁️ Cuaca:
            {weather['description']}

            🌡 Suhu:
            {weather['temperature']} °C
            """
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "💨 Angin",
            f"{weather['wind']} km/jam"
        )

        col2.metric(
            "🌊 Gelombang",
            f"{weather['wave']} m"
        )

        col3.metric(
            "💧 Kelembapan",
            f"{weather['rain']} %"
        )

        st.subheader("📡 Analisis Kondisi Laut")

        if status == "AMAN":

            st.success(
                "✅ Kondisi Laut AMAN"
            )

        elif status == "WASPADA":

            st.warning(
                "⚠️ Kondisi Laut WASPADA"
            )

        else:

            st.error(
                "🚨 Kondisi Laut TIDAK AMAN"
            )

        st.info(
            f"📢 Rekomendasi: "
            f"{result['recommendation']}"
        )

        st.caption(
            f"""
            Update:
            {result['time']}

            Sumber:
            {weather['source']}
            """
        )


# =====================================
# STATISTIK
# =====================================
elif menu == "📊 Statistik":

    st.title("📊 Statistik Cuaca")

    if st.session_state.last_result:

        weather = st.session_state.last_result[
            "weather"
        ]

        df = pd.DataFrame({

            "Parameter": [

                "Angin",
                "Gelombang",
                "Kelembapan"
            ],

            "Nilai": [

                weather["wind"],
                weather["wave"],
                weather["rain"]
            ]
        })

        st.bar_chart(
            df.set_index("Parameter")
        )

    else:

        st.warning(
            "Lakukan analisis cuaca terlebih dahulu."
        )


# =====================================
# KESELAMATAN
# =====================================
elif menu == "📖 Keselamatan":

    st.title("📖 Panduan Keselamatan")

    st.markdown("""
    <div class="custom-card">

    ✦ Gunakan life jacket<br><br>

    ✦ Periksa kondisi kapal<br><br>

    ✦ Bawa alat komunikasi<br><br>

    ✦ Pantau cuaca sebelum melaut<br><br>

    ✦ Hindari gelombang tinggi<br><br>

    ✦ Jangan melaut saat badai

    </div>
    """, unsafe_allow_html=True)


# =====================================
# HISTORY
# =====================================
elif menu == "📜 Riwayat":

    st.title("📜 Riwayat Analisis")

    if st.session_state.history:

        df = pd.DataFrame(
            st.session_state.history
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.warning(
            "Belum ada riwayat analisis."
        )


# =====================================
# ABOUT
# =====================================
elif menu == "ℹ Tentang":

    st.title("ℹ Tentang Blue Ocean")

    st.markdown("""
    <div class="custom-card">

    <h3>🌊 BLUE OCEAN</h3>

    <p>
    Blue Ocean merupakan sistem
    prediksi cuaca laut untuk nelayan Indonesia
    berbasis Artificial Intelligence.
    </p>

    <h4>🚀 Teknologi</h4>

    ✦ Python<br>
    ✦ Streamlit<br>
    ✦ SQLite<br>
    ✦ Forward Chaining<br>
    ✦ Artificial Intelligence

    </div>
    """, unsafe_allow_html=True)