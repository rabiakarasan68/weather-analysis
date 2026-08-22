import streamlit as st 
from datetime import date
import psycopg2
import pandas as pd 
import requests 
import plotly.express as px 
import plotly.graph_objects as go 
import os
import json 

st.set_page_config(
    page_title="Weather Analysis", 
    page_icon="🌤️",
    layout="wide" 
)

st.title("🌤️ Hava Durumu Analiz Dashboard'u") 
st.caption( 
    "Seçilen tarih aralığı ve şehre göre hava durumu verilerini analiz edin."
)

cities = [
    "Adana",
    "Adıyaman",
    "Afyonkarahisar",
    "Ağrı",
    "Aksaray",
    "Amasya",
    "Ankara",
    "Antalya",
    "Ardahan",
    "Artvin",
    "Aydın",
    "Balıkesir",
    "Bartın",
    "Batman",
    "Bayburt",
    "Bilecik",
    "Bingöl",
    "Bitlis",
    "Bolu",
    "Burdur",
    "Bursa",
    "Çanakkale",
    "Çankırı",
    "Çorum",
    "Denizli",
    "Diyarbakır",
    "Düzce",
    "Edirne",
    "Elazığ",
    "Erzincan",
    "Erzurum",
    "Eskişehir",
    "Gaziantep",
    "Giresun",
    "Gümüşhane",
    "Hakkari",
    "Hatay",
    "Iğdır",
    "Isparta",
    "İstanbul",
    "İzmir",
    "Kahramanmaraş",
    "Karabük",
    "Karaman",
    "Kars",
    "Kastamonu",
    "Kayseri",
    "Kilis",
    "Kırıkkale",
    "Kırklareli",
    "Kırşehir",
    "Kocaeli",
    "Konya",
    "Kütahya",
    "Malatya",
    "Manisa",
    "Mardin",
    "Mersin",
    "Muğla",
    "Muş",
    "Nevşehir",
    "Niğde",
    "Ordu",
    "Osmaniye",
    "Rize",
    "Sakarya",
    "Samsun",
    "Siirt",
    "Sinop",
    "Sivas",
    "Şanlıurfa",
    "Şırnak",
    "Tekirdağ",
    "Tokat",
    "Trabzon",
    "Tunceli",
    "Uşak",
    "Van",
    "Yalova",
    "Yozgat",
    "Zonguldak",
    "Tüm Türkiye"
]

city_coordinates = {
    "Adana": (37.0000, 35.3213),
    "Adıyaman": (37.7648, 38.2786),
    "Afyonkarahisar": (38.7569, 30.5387),
    "Ağrı": (39.7191, 43.0503),
    "Aksaray": (38.3687, 34.0370),
    "Amasya": (40.6499, 35.8353),
    "Ankara": (39.9334, 32.8597),
    "Antalya": (36.8969, 30.7133),
    "Ardahan": (41.1105, 42.7022),
    "Artvin": (41.1828, 41.8183),
    "Aydın": (37.8560, 27.8416),
    "Balıkesir": (39.6484, 27.8826),
    "Bartın": (41.6344, 32.3375),
    "Batman": (37.8812, 41.1351),
    "Bayburt": (40.2552, 40.2249),
    "Bilecik": (40.1500, 29.9833),
    "Bingöl": (38.8847, 40.4939),
    "Bitlis": (38.4000, 42.1167),
    "Bolu": (40.7350, 31.6061),
    "Burdur": (37.7203, 30.2908),
    "Bursa": (40.1950, 29.0600),
    "Çanakkale": (40.1553, 26.4142),
    "Çankırı": (40.6000, 33.6167),
    "Çorum": (40.5506, 34.9556),
    "Denizli": (37.7765, 29.0864),
    "Diyarbakır": (37.9144, 40.2306),
    "Düzce": (40.8438, 31.1565),
    "Edirne": (41.6772, 26.5557),
    "Elazığ": (38.6810, 39.2264),
    "Erzincan": (39.7500, 39.5000),
    "Erzurum": (39.9000, 41.2700),
    "Eskişehir": (39.7767, 30.5206),
    "Gaziantep": (37.0662, 37.3833),
    "Giresun": (40.9128, 38.3895),
    "Gümüşhane": (40.4386, 39.5086),
    "Hakkari": (37.5833, 43.7333),
    "Hatay": (36.2028, 36.1600),
    "Iğdır": (39.9237, 44.0450),
    "Isparta": (37.7648, 30.5566),
    "İstanbul": (41.0082, 28.9784),
    "İzmir": (38.4237, 27.1428),
    "Kahramanmaraş": (37.5753, 36.9228),
    "Karabük": (41.2061, 32.6204),
    "Karaman": (37.1811, 33.2150),
    "Kars": (40.6013, 43.0975),
    "Kastamonu": (41.3887, 33.7827),
    "Kayseri": (38.7312, 35.4787),
    "Kilis": (36.7184, 37.1212),
    "Kırıkkale": (39.8468, 33.5153),
    "Kırklareli": (41.7355, 27.2253),
    "Kırşehir": (39.1458, 34.1639),
    "Kocaeli": (40.7654, 29.9408),
    "Konya": (37.8746, 32.4932),
    "Kütahya": (39.4167, 29.9833),
    "Malatya": (38.3552, 38.3095),
    "Manisa": (38.6191, 27.4289),
    "Mardin": (37.3212, 40.7245),
    "Mersin": (36.8121, 34.6415),
    "Muğla": (37.2153, 28.3636),
    "Muş": (38.9462, 41.7539),
    "Nevşehir": (38.6244, 34.7239),
    "Niğde": (37.9667, 34.6833),
    "Ordu": (40.9839, 37.8764),
    "Osmaniye": (37.0742, 36.2478),
    "Rize": (41.0201, 40.5234),
    "Sakarya": (40.7731, 30.3948),
    "Samsun": (41.2867, 36.3300),
    "Siirt": (37.9333, 41.9500),
    "Sinop": (42.0231, 35.1531),
    "Sivas": (39.7477, 37.0179),
    "Şanlıurfa": (37.1674, 38.7955),
    "Şırnak": (37.4187, 42.4918),
    "Tekirdağ": (40.9781, 27.5110),
    "Tokat": (40.3167, 36.5500),
    "Trabzon": (41.0015, 39.7178),
    "Tunceli": (39.3074, 39.4388),
    "Uşak": (38.6823, 29.4082),
    "Van": (38.5012, 43.3730),
    "Yalova": (40.6500, 29.2667),
    "Yozgat": (39.8181, 34.8147),
    "Zonguldak": (41.4564, 31.7987)
}

@st.cache_data 
def get_turkey_geojson():
    geojson_file = "turkey_provinces.geojson" 

    if os.path.exists(geojson_file):
        return json.load( 
            open(
                geojson_file,
                "r",
                encoding="utf-8"
            )
        )

    url = (
        "https://datahub.io/core/geo-ne-admin1/"
        "_r/-/data/admin1.geojson"
    )

    response = requests.get( 
        url,
        timeout=120
    )

    response.raise_for_status() 

    world_geojson = response.json() 

    turkey_features = [] 

    for feature in world_geojson["features"]: 

        properties = feature["properties"] 

        if ( 
            properties.get("admin") == "Turkey"
            or properties.get("adm0_a3") == "TUR"
        ):

            turkey_features.append(feature) 

    if len(turkey_features) == 0:

        raise ValueError(
            "Türkiye illeri GeoJSON içerisinde bulunamadı."
        )

    turkey_geojson = { 
        "type": "FeatureCollection",
        "features": turkey_features
    }

    with open(
        geojson_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump( 
            turkey_geojson,
            file,
            ensure_ascii=False
        )

    return turkey_geojson

def load_turkey_geojson():
    return get_turkey_geojson()

def create_connection():
    try:
        connection = psycopg2.connect(
            host="Host",
            database="Database",
            user="User",
            password="Password",
            port="Port"
        )

        return connection 

    except psycopg2.Error as e: 
        st.error("❌ PostgreSQL veritabanına bağlanılamadı.")
        st.error(f"Hata: {e}")
        st.stop()

def get_current_weather(city): 

    latitude, longitude = city_coordinates[city]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "current": ",".join([
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature", 
            "precipitation",
            "wind_speed_10m",
            "weather_code" 
        ]),

        "timezone": "Europe/Istanbul"
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status() 

    return response.json() 

def get_historical_weather(city, start_date, end_date):
    latitude, longitude = city_coordinates[city]

    url = "https://archive-api.open-meteo.com/v1/archive" 

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),

        "daily": ",".join([
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "wind_speed_10m_max"
        ]),

        "timezone": "Europe/Istanbul"
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if "daily" not in data:
        raise ValueError("API günlük hava durumu verisi döndürmedi.")

    daily = data["daily"] 

    df = pd.DataFrame({
        "city": city,
        "date": daily["time"],
        "max_temperature": daily["temperature_2m_max"],
        "min_temperature": daily["temperature_2m_min"],
        "precipitation": daily["precipitation_sum"],
        "max_wind_speed": daily["wind_speed_10m_max"]
    })

    df["date"] = pd.to_datetime(
        df["date"]
    ).dt.date

    return df 

def save_weather_to_database(city, df, show_message=True): 
    connection = create_connection() 
    cursor=None 

    try:
        cursor = connection.cursor() 

        query = """
            INSERT INTO weather_history (
                city,
                date,
                max_temperature,
                min_temperature,
                precipitation,
                max_wind_speed
            )
            VALUES (%s, %s, %s, %s, %s, %s)

            ON CONFLICT (city, date)
            DO UPDATE SET
                max_temperature = EXCLUDED.max_temperature,
                min_temperature = EXCLUDED.min_temperature,
                precipitation = EXCLUDED.precipitation,
                max_wind_speed = EXCLUDED.max_wind_speed;
        """

        for _, row in df.iterrows(): 

            cursor.execute( 
                query,
                (
                    city,
                    row["date"],
                    row["max_temperature"],
                    row["min_temperature"],
                    row["precipitation"],
                    row["max_wind_speed"]
                )
            )

        connection.commit() 

    except psycopg2.Error as e:

        connection.rollback() 

        st.error(
            f"{city} PostgreSQL kayıt hatası: {e}"
        )

    finally: 
        if cursor is not None:
            cursor.close()
        connection.close()

def get_history_from_database( 
    city,
    start_date,
    end_date
):

    connection = create_connection()

    query = """
        SELECT
            city,
            date,
            max_temperature,
            min_temperature,
            precipitation,
            max_wind_speed
        FROM weather_history
        WHERE date BETWEEN %s AND %s
    """

    params = [
        start_date,
        end_date
    ]

    if city != "Tüm Türkiye":

        query += " AND city = %s"
        params.append(city)

    query += """
        ORDER BY city, date;
    """

    try:

        df = pd.read_sql( 
            query,
            connection,
            params=params
        )

        return df

    except Exception as e:

        st.error(
            f"PostgreSQL'den veri alınamadı: {e}"
        )

        return pd.DataFrame()

    finally:

        connection.close()


def get_weather_description(weather_code):
    weather_codes = {
        0: "☀️ Açık",
        1: "🌤️ Çoğunlukla açık",
        2: "⛅ Kısmen bulutlu",
        3: "☁️ Kapalı",
        45: "🌫️ Sisli",
        48: "🌫️ Kırağılı sis",
        51: "🌦️ Hafif çisenti",
        53: "🌦️ Orta şiddette çisenti",
        55: "🌧️ Yoğun çisenti",
        61: "🌦️ Hafif yağmur",
        63: "🌧️ Orta şiddette yağmur",
        65: "🌧️ Kuvvetli yağmur",
        71: "🌨️ Hafif kar",
        73: "🌨️ Orta şiddette kar",
        75: "❄️ Kuvvetli kar",
        80: "🌦️ Hafif sağanak",
        81: "🌧️ Orta sağanak",
        82: "🌧️ Kuvvetli sağanak",
        95: "⛈️ Gök gürültülü fırtına",
        96: "⛈️ Dolu ihtimalli fırtına",
        99: "⛈️ Kuvvetli dolulu fırtına"
    }
    return weather_codes.get(
        weather_code,
        "Bilinmeyen hava durumu"
    )

st.sidebar.title("🔎 Analiz Filtreleri")

st.sidebar.caption(
    "Analiz için tarih ve şehir seçin."
)

start_date = st.sidebar.date_input(
    "Başlangıç Tarihi",
    value=date(2026, 8, 1)
)

end_date = st.sidebar.date_input(
    "Bitiş Tarihi",
    value=date(2026, 8, 5)
)

if start_date > end_date:

    st.sidebar.error(
        "Başlangıç tarihi, bitiş tarihinden sonra olamaz."
    )

    st.stop() 

selected_city = st.sidebar.selectbox(
    "Şehir seçin",
    cities
)

def normalize_city_name(name):

    replacements = {
        "İ": "I", 
        "ı": "i",
        "Ş": "S",
        "ş": "s",
        "Ğ": "G",
        "ğ": "g",
        "Ü": "U",
        "ü": "u",
        "Ö": "O",
        "ö": "o",
        "Ç": "C",
        "ç": "c"
    }

    for old, new in replacements.items():
        name = name.replace(old, new)

    return name.lower()

def create_turkey_map(df, selected_city):

    turkey_geojson = load_turkey_geojson() 

    province_names = [
        feature["properties"]["name"]
        for feature in turkey_geojson["features"]
    ]

    map_df = pd.DataFrame({ 
        "city": province_names
    })

    map_df["map_value"] = 0

    weather_df = df.copy()

    weather_df["average_temperature"] = (
        weather_df["max_temperature"] + 
        weather_df["min_temperature"]
    ) / 2

    weather_summary = (
        weather_df
        .groupby("city") 
        .agg(
            average_temperature = (
                "average_temperature",
                "mean"
            ),

            max_temperature=(
                "max_temperature",
                "max"
            ),

            min_temperature = (
                "min_temperature",
                "min"
            ),

            precipitation=(
                "precipitation",
                "sum"
            ),

            max_wind_speed=(
                "max_wind_speed",
                "max"
            )
        )
        .reset_index()
    )

    map_df["normalized"] = map_df["city"].apply(
        normalize_city_name
    )

    weather_summary["normalized"] = (
        weather_summary["city"]
        .apply(normalize_city_name)
    )

    map_df = map_df.merge(
        weather_summary.drop(
            columns=["city"] 
        ),
        on="normalized",
        how="left"
    )

    selected_normalized = normalize_city_name(
        selected_city
    )

    if selected_city != "Tüm Türkiye":
        map_df.loc[
            map_df["normalized"] == selected_normalized,
            "map_value"
        ] = 1

        title = f"📍 {selected_city} - Türkiye Haritası"

        color_scale = [
            [0, "#E5E7EB"],
            [0.5, "#E5E7EB"],
            [1, "#EF4444"]
        ]
    else:
        map_df["map_value"] = (
            map_df["average_temperature"]
        )

        title=(
            "🇹🇷 Türkiye Ortalama Sıcaklık Haritası"
        )

        color_scale = "RdYlBu_r"

    fig = px.choropleth( 
        map_df,
        geojson=turkey_geojson, 
        locations="city", 
        featureidkey="properties.name", 
        color="map_value",
        color_continuous_scale=color_scale,
        hover_name="city",
        hover_data={
            "average_temperature": ":.1f",
            "max_temperature": ":.1f",
            "min_temperature": ":.1f",
            "precipitation": ":.1f",
            "max_wind_speed": ":.1f",
            "map_value": False,
            "normalized": False
        },
        title=title
    )

    if selected_city != "Tüm Türkiye":

        hover_text = []

        for _, row in map_df.iterrows():

            if row["normalized"] == selected_normalized:

                hover_text.append(
                    f"<b>{row['city']}</b><br>"
                    f"🌡️ Ortalama Sıcaklık: "
                    f"{row['average_temperature']:.1f} °C<br>"
                    f"🔥 Maksimum Sıcaklık: "
                    f"{row['max_temperature']:.1f} °C<br>"
                    f"❄️ Minimum Sıcaklık: "
                    f"{row['min_temperature']:.1f} °C<br>"
                    f"🌧️ Toplam Yağış: "
                    f"{row['precipitation']:.1f} mm<br>"
                    f"💨 Maksimum Rüzgar: "
                    f"{row['max_wind_speed']:.1f} km/h"
                )

            else:
                hover_text.append("")

        fig.update_traces(
            text=hover_text,
            hovertemplate="%{text}<extra></extra>"
        )

    else:

        fig.update_traces(
            hovertemplate=(
                "<b>%{location}</b><br>"
                "🌡️ Ortalama Sıcaklık: %{customdata[0]:.1f} °C<br>"
                "🔥 Ortalama Max: %{customdata[1]:.1f} °C<br>"
                "❄️ Ortalama Min: %{customdata[2]:.1f} °C<br>"
                "🌧️ Toplam Yağış: %{customdata[3]:.1f} mm<br>"
                "💨 Maksimum Rüzgar: %{customdata[4]:.1f} km/h"
                "<extra></extra>"
            )
        )

    fig.update_geos(
        visible=False
    )

    fig.update_layout(
        height=700,

        margin=dict(
            l=0,
            r=0,
            t=50,
            b=0
        ),

        coloraxis_showscale = (
            selected_city == "Tüm Türkiye"
        )
    )

    return fig

if selected_city != "Tüm Türkiye":

    if st.button("🌤️ Güncel Hava Durumunu Getir"):
        try:
            weather_data = get_current_weather(
                selected_city
            )

            current = weather_data["current"] 

            weather_description = get_weather_description(
                current["weather_code"] 
            )

            st.markdown(f"## 🌤️ {selected_city} - Güncel Hava Durumu")

            st.markdown(
                f"""
                <div style="text-align: center; padding: 20px;">
                    <div style="font-size: 22px; font-weight: 600;">
                        {weather_description}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "🌡️ Sıcaklık",
                    f'{current["temperature_2m"]} °C'
                )

            with col2:
                st.metric(
                    "💧 Nem",
                    f'{current["relative_humidity_2m"]} %'
                )

            with col3:
                st.metric(
                    "🌡️ Hissedilen",
                    f'{current["apparent_temperature"]} °C'
                )

            with col4:
                st.metric(
                    "💨 Rüzgar",
                    f'{current["wind_speed_10m"]} km/h'
                )

        except (requests.RequestException, KeyError) as e:

            st.error(
                f"Hava durumu verisi alınamadı: {e}"
            )

if selected_city != "Tüm Türkiye":

    if st.button("📅 Veriyi Getir"):

        try:

            historical_df = get_historical_weather(
                selected_city,
                start_date,
                end_date
            )

            save_weather_to_database( 
                selected_city,
                historical_df
            )

            st.subheader(
                f"📅 {selected_city} Hava Verileri"
            )

            st.dataframe(
                historical_df, 
                use_container_width=True,
                hide_index=True
            )

        except (requests.RequestException, ValueError) as e:

            st.error(
                f"❌ Hava verisi alınamadı: {e}"
            )

analyze_button = st.button(
    "📊 Analiz Et",
    type="primary"
)

if analyze_button:
    # TEK ŞEHİR
    if selected_city != "Tüm Türkiye":

        historical_df = get_history_from_database( 
            selected_city,
            start_date,
            end_date
        )    

        if historical_df.empty:
            st.warning(
                "PostgreSQL'de seçilen tarih aralığında veri bulunamadı."
            )

            st.stop() 

        st.subheader(
            f"🌤️ {selected_city} Hava Durumu Analizi"
        )

        st.subheader(
            "🗺️ İl Haritası"
        )

        fig = create_turkey_map( 
            historical_df,
            selected_city
        )

        st.plotly_chart( 
            fig,
            use_container_width=True
        )

        st.subheader("📋 Detaylı Hava Durumu Verileri")

        display_df = historical_df.copy() 

        display_df = display_df.rename(
            columns={ 
                "city": "Şehir",
                "date": "Tarih",
                "max_temperature": "🔥 Maksimum Sıcaklık (°C)",
                "min_temperature": "❄️ Minimum Sıcaklık (°C)",
                "precipitation": "🌧️ Yağış (mm)",
                "max_wind_speed": "💨 Maksimum Rüzgar (km/h)"
            }
        )

        display_df["🔥 Maksimum Sıcaklık (°C)"] = (
            display_df["🔥 Maksimum Sıcaklık (°C)"].round(1) 
        )

        display_df["❄️ Minimum Sıcaklık (°C)"] = (
            display_df["❄️ Minimum Sıcaklık (°C)"].round(1)
        )

        display_df["🌧️ Yağış (mm)"] = (
            display_df["🌧️ Yağış (mm)"].round(1)
        )

        display_df["💨 Maksimum Rüzgar (km/h)"] = (
            display_df["💨 Maksimum Rüzgar (km/h)"].round(1)
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Tarih": st.column_config.DateColumn(
                    "📅 Tarih",
                    format="DD.MM.YYYY"
                )
            }
        )

        average_max = historical_df[
            "max_temperature" 
        ].mean()

        average_min = historical_df[
            "min_temperature"
        ].mean()

        total_precipitation = historical_df[
            "precipitation" 
        ].sum()

        max_temperature = historical_df[
            "max_temperature" 
        ].max()

        min_temperature = historical_df[
            "min_temperature" 
        ].min()

        st.markdown("### 📊 Hava Durumu Özeti")
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "🔥 En Yüksek Sıcaklık",
                f"{max_temperature:.1f} °C"
            )

        with col2:
            st.metric(
                "❄️ En Düşük Sıcaklık",
                f"{min_temperature:.1f} °C"
            )

        with col3:
            st.metric(
                "🌡️ Ortalama Sıcaklık",
                f"{average_max:.1f} °C"
            )

        with col4:
            st.metric(
                "🌧️ Toplam Yağış",
                f"{total_precipitation:.1f} mm"
            )

        st.markdown("### 📈 Hava Durumu Grafikleri")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### 🌡️ Günlük Sıcaklık")

            fig_temperature = go.Figure() 

            fig_temperature.add_trace(
                go.Scatter( 
                    x=historical_df["date"],
                    y=historical_df["max_temperature"],
                    mode="lines+markers",
                    name="Maksimum",
                    hovertemplate=
                        "<b>%{x}</b><br>" +
                        "🔥 Maksimum: %{y:.1f} °C" +
                        "<extra></extra>"
                )
            )

            fig_temperature.add_trace(
                go.Scatter( 
                    x=historical_df["date"],
                    y=historical_df["min_temperature"],
                    mode="lines+markers",
                    name="Minimum",
                    hovertemplate=
                        "<b>%{x}</b><br>" +
                        "❄️ Minimum: %{y:.1f} °C" +
                        "<extra></extra>"
                )
            )

            fig_temperature.update_layout(
                height=400,
                xaxis_title="Tarih",
                yaxis_title="Sıcaklık (°C)",
                hovermode="x unified",
                margin=dict(
                    l=20,
                    r=20,
                    t=20,
                    b=20
                )
            )

            st.plotly_chart(
                fig_temperature,
                use_container_width=True
            )

        with col2:
            st.markdown("#### 🌧️ Günlük Yağış")

            fig_precipitation = go.Figure()

            fig_precipitation.add_trace(
                go.Bar( 
                    x=historical_df["date"],
                    y=historical_df["precipitation"],
                    name="Yağış",
                    hovertemplate=
                        "<b>%{x}</b><br>" +
                        "🌧️ Yağış: %{y:.1f} mm" +
                        "<extra></extra>"
                )
            )

            fig_precipitation.update_layout(
                height=400,
                xaxis_title="Tarih",
                yaxis_title="Yağış (mm)",
                hovermode="x unified",
                margin=dict(
                    l=20,
                    r=20,
                    t=20,
                    b=20
                )
            )

            st.plotly_chart(
                fig_precipitation,
                use_container_width=True
            )

        st.markdown("#### 💨 Günlük Maksimum Rüzgar")

        fig_wind = go.Figure()

        fig_wind.add_trace(
            go.Scatter( 
                x=historical_df["date"],
                y=historical_df["max_wind_speed"],
                mode="lines+markers",
                name="Maksimum Rüzgar",
                hovertemplate=
                    "<b>%{x}</b><br>" +
                    "💨 Maksimum Rüzgar: %{y:.1f} km/h" +
                    "<extra></extra>"
            )
        )

        fig_wind.update_layout(
            height=400,
            xaxis_title="Tarih",
            yaxis_title="Rüzgar (km/h)",
            hovermode="x unified",
            margin=dict(
                l=20,
                r=20,
                t=20,
                b=20
            )
        )

        st.plotly_chart(
            fig_wind,
            use_container_width=True
        )

        csv_data = historical_df.to_csv( 
            index=False,
            encoding="utf-8-sig"
        )

        st.download_button( 
            "📥 Verileri İndir",
            data=csv_data,
            file_name=f"{selected_city}_weather.csv",
            mime="text/csv"
        )

        st.stop() 

    else:
        st.info(
            "🇹🇷 PostgreSQL'den 81 ilin verileri getiriliyor..."
        )

        try:
            turkey_daily_df = get_history_from_database(
                "Tüm Türkiye", 
                start_date,
                end_date
            )

        except Exception as e:
            st.error(
                f"Türkiye verileri alınamadı: {e}"
            )

            st.stop()

        if turkey_daily_df.empty:
            st.warning(
                "Seçilen tarih aralığında PostgreSQL'de "
                "Türkiye verisi bulunamadı."
            )

            st.stop()

        st.subheader(
            "🇹🇷 Türkiye Günlük Hava Durumu Verileri"
        )

        st.dataframe(
            turkey_daily_df,
            use_container_width=True,
            hide_index=True
        )

        turkey_df = (
            turkey_daily_df
            .groupby("city") 
            .agg(
                average_max_temperature=(
                    "max_temperature",
                    "mean"
                ),

                average_min_temperature=(
                    "min_temperature",
                    "mean"
                ),

                total_precipitation=(
                    "precipitation",
                    "sum"
                ),

                max_wind_speed=(
                    "max_wind_speed",
                    "max"
                )
            )
            .reset_index()
        )

        turkey_df["average_temperature"] = (
            turkey_df["average_max_temperature"] +
            turkey_df["average_min_temperature"]
        ) / 2

        st.subheader(
            "🗺️ 🇹🇷 Türkiye Hava Durumu Haritası"
        )

        turkey_geojson = load_turkey_geojson()

        fig = px.choropleth(
            turkey_df,
            geojson=turkey_geojson,
            locations="city",
            featureidkey="properties.name",
            color="average_temperature", 
            color_continuous_scale="RdYlBu_r",
            hover_name="city",

            hover_data={
                "average_temperature": ":.1f",
                "average_max_temperature": ":.1f",
                "average_min_temperature": ":.1f",
                "total_precipitation": ":.1f",
                "max_wind_speed": ":.1f"
            },

            labels={
                "average_temperature": "Ortalama Sıcaklık °C",
                "average_max_temperature": "Ort. Max °C",
                "average_min_temperature": "Ort. Min °C",
                "total_precipitation": "Toplam Yağış mm",
                "max_wind_speed": "Max Rüzgar km/h"
            }
        )

        fig.update_geos(
            fitbounds="locations",
            visible=False
        )

        fig.update_layout(
            height=700,
            margin=dict(
                l=0,
                r=0,
                t=50,
                b=0
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        hottest_city = turkey_df.loc[ 
            turkey_df[
                "average_max_temperature"
            ].idxmax() 
        ]

        coldest_city = turkey_df.loc[
            turkey_df[
                "average_min_temperature"
            ].idxmin() 
        ]

        rainiest_city = turkey_df.loc[
            turkey_df[
                "total_precipitation"
            ].idxmax()
        ]

        st.subheader(
            "🇹🇷 Türkiye Hava Durumu Analizi"
        )

        col1, col2, col3 = st.columns(3) 

        with col1:
            st.metric(
                "🔥 En sıcak il",
                hottest_city["city"],
                f'{hottest_city["average_max_temperature"]:.1f} °C'
            )

        with col2:
            st.metric(
                "❄️ En soğuk il",
                coldest_city["city"],
                f'{coldest_city["average_min_temperature"]:.1f} °C'
            )

        with col3:
            st.metric(
                "🌧️ En fazla yağış",
                rainiest_city["city"],
                f'{rainiest_city["total_precipitation"]:.1f} mm'
            )

        st.subheader(
            "🌡️ 81 İl Sıcaklık Karşılaştırması"
        )

        temperature_chart = turkey_df[ 
            [
                "city",
                "average_max_temperature",
                "average_min_temperature"
            ]
        ].set_index("city") 

        st.bar_chart( 
            temperature_chart,
            use_container_width=True
        )

        st.subheader(
            "🌧️ 81 İl Yağış Karşılaştırması"
        )

        precipitation_chart = turkey_df[
            [
                "city",
                "total_precipitation"
            ]
        ].set_index("city")

        st.bar_chart(
            precipitation_chart,
            use_container_width=True
        )

        st.subheader(
            "📋 Türkiye Hava Durumu Verileri"
        )

        st.dataframe( 
            turkey_df,
            use_container_width=True,
            hide_index=True
        )

        csv_turkey = turkey_df.to_csv(
            index=False,
            encoding="utf-8-sig"
        )

        st.download_button( 
            label="🇹🇷 Türkiye Verilerini İndir",
            data=csv_turkey,
            file_name="turkey_weather_analysis.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.stop()
