import streamlit as st
import sqlite3
from datetime import datetime
import pandas as pd
import time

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
# CUSTOM UI
# =====================================
st.markdown("""
<style>

/* background */
.main{
    background:linear-gradient(
        135deg,
        #e0f2fe,
        #dbeafe
    );
}


/* sidebar */
section[data-testid="stSidebar"]{
    background:linear-gradient(
        180deg,
        #0284c7,
        #1d4ed8
    );
}


/* sidebar text */
section[data-testid="stSidebar"] *{
    color:white !important;
}


/* text */
h1,h2,h3,h4,p,label{
    color:#0f172a !important;
    font-weight:bold;
}


/* selectbox */
div[data-baseweb="select"]{

    background:white;

    border-radius:15px;

    border:2px solid #38bdf8;
}


/* buttons */
.stButton button{

    width:100%;

    height:55px;

    border-radius:15px;

    background:#0284c7;

    color:white;

    font-size:18px;

    font-weight:bold;

    border:none;
}


/* metric cards */
div[data-testid="metric-container"]{

    background:white;

    border-radius:20px;

    padding:20px;

    border-left:8px solid #0284c7;

    box-shadow:
        0 5px 15px rgba(
            0,
            0,
            0,
            0.1
        );
}


/* alert */
div[data-testid="stAlert"]{
    border-radius:15px;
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
def classify(
        value,
        low,
        medium):

    if value < low:
        return "RENDAH"

    elif value < medium:
        return "SEDANG"

    return "TINGGI"



def inference(
        wind,
        wave,
        rain):

    score = 0


    for item in [

        wind,
        wave,
        rain
    ]:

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
st.sidebar.title(
    "🌊 BLUE OCEAN"
)


menu = st.sidebar.radio(

    "Menu",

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

    st.markdown(
        """
        # 🌊 BLUE OCEAN

        ### Smart Fisherman AI Indonesia
        """
    )


    st.success(
        """
        Sistem prediksi cuaca
        dan keamanan melaut
        berbasis Artificial Intelligence.
        """
    )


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



# =====================================
# ANALISIS
# =====================================
elif menu == "🌦 Analisis Cuaca":

    st.title(
        "🌦 Analisis Cuaca"
    )


    cursor.execute("""
        SELECT id,nama
        FROM provinsi
        ORDER BY nama
    """)

    provinces = cursor.fetchall()


    selected_province = st.selectbox(

        "📍 Pilih Provinsi",

        [p[1] for p in provinces]
    )


    province_id = next(

        p[0]

        for p in provinces

        if p[1] == selected_province
    )


    cursor.execute(
        """
        SELECT id,nama
        FROM kabupaten
        WHERE provinsi_id=?
        ORDER BY nama
        """,
        (province_id,)
    )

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


    cursor.execute(
        """
        SELECT id,nama
        FROM desa
        WHERE kabupaten_id=?
        ORDER BY nama
        """,
        (district_id,)
    )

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


    if st.button(
            "🔍 Analisis Cuaca"):


        with st.spinner(
                "🔄 AI sedang menganalisis..."):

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

                "time":
                    datetime.now()
            }


            st.session_state.last_result = result


            st.session_state.history.append({

                "Waktu":
                    str(
                        datetime.now()
                    ),

                "Lokasi":
                    selected_village,

                "Status":
                    status
            })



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


        if status == "AMAN":

            st.success(
                "✅ AMAN"
            )

        elif status == "WASPADA":

            st.warning(
                "⚠️ WASPADA"
            )

        else:

            st.error(
                "🚨 TIDAK AMAN"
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

    st.title(
        "📊 Statistik"
    )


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
            df.set_index(
                "Parameter"
            )
        )

    else:

        st.warning(
            "Lakukan analisis dahulu."
        )



# =====================================
# SAFETY
# =====================================
elif menu == "📖 Keselamatan":

    st.title(
        "📖 Panduan Keselamatan"
    )


    st.info(
        """
        ✅ Gunakan life jacket

        ✅ Periksa kapal

        ✅ Bawa alat komunikasi

        ✅ Pantau cuaca

        ✅ Hindari gelombang tinggi
        """
    )



# =====================================
# HISTORY
# =====================================
elif menu == "📜 Riwayat":

    st.title(
        "📜 Riwayat Analisis"
    )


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
            "Belum ada riwayat."
        )



# =====================================
# ABOUT
# =====================================
elif menu == "ℹ Tentang":

    st.title(
        "ℹ Tentang Blue Ocean"
    )

    st.write(
        """
        Blue Ocean merupakan
        sistem prediksi cuaca
        untuk nelayan Indonesia.

        Teknologi:

        ✔ Python  
        ✔ Streamlit  
        ✔ Forward Chaining  
        ✔ Artificial Intelligence  
        """
    )