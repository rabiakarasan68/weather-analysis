# 🌤️ Weather Analysis

A weather analysis dashboard developed with Python, Streamlit, PostgreSQL, Open-Meteo API, Pandas, and Plotly.

The application allows users to retrieve current and historical weather data, store historical data in PostgreSQL, and analyze weather conditions for Turkish provinces through interactive tables, charts, and maps.

## 📌 Project Overview

This project was developed to practice:

- Working with REST APIs
- PostgreSQL database integration
- Data collection and storage
- Data analysis with Pandas
- Interactive data visualization
- Streamlit dashboard development
- Geographic data visualization with GeoJSON

The application supports weather analysis for **81 provinces of Türkiye**.

## ✨ Features

- 🌤️ Get current weather information
- 📅 Retrieve historical weather data
- 🇹🇷 Analyze weather data for 81 Turkish provinces
- 🗺️ Interactive Türkiye weather map
- 🌡️ Temperature analysis
- 🌧️ Precipitation analysis
- 💨 Maximum wind speed analysis
- 📊 Interactive Plotly charts
- 📋 Detailed weather data tables
- 📥 Download analysis results as CSV
- 💾 Store historical weather data in PostgreSQL
- 🔄 Update existing database records using `ON CONFLICT`

## 🛠️ Technologies

- **Python**
- **Streamlit**
- **PostgreSQL**
- **Pandas**
- **Requests**
- **Plotly**
- **psycopg2**
- **GeoJSON**
- **Open-Meteo API**

## 🌐 Data Source

Weather data is provided by the **Open-Meteo API**.

The project uses:

- Open-Meteo Forecast API for current weather
- Open-Meteo Archive API for historical weather

The application retrieves weather information using latitude and longitude coordinates for each province.

## 📊 Dashboard

The dashboard provides two main analysis modes.

### 🏙️ Single Province Analysis

Users can select a province and a date range to:

- Retrieve historical weather data
- View daily weather data
- Calculate average temperatures
- Find maximum and minimum temperatures
- Calculate total precipitation
- Analyze maximum wind speed
- View the selected province on the Türkiye map
- Visualize temperature, precipitation, and wind speed
- Download the data as CSV

### 🇹🇷 Türkiye Analysis

Users can select **"Tüm Türkiye"** to analyze available data for all provinces.

The dashboard provides:

- 🗺️ Türkiye temperature map
- 🔥 Hottest province
- ❄️ Coldest province
- 🌧️ Province with the highest precipitation
- 🌡️ Temperature comparison between provinces
- 🌧️ Precipitation comparison between provinces
- 📋 Province-level analysis table
- 📥 CSV export

## 🗺️ Map Visualization

The project uses a GeoJSON file containing the administrative boundaries of Turkish provinces.

The file:

```text
turkey_provinces.geojson

is used together with Plotly to create the interactive Türkiye map.

The map can display weather information such as:

Average temperature
Maximum temperature
Minimum temperature
Total precipitation
Maximum wind speed

Files
app.py

Main Streamlit application.

It handles:

User interface
API requests
PostgreSQL connection
Historical data retrieval
Data analysis
Interactive charts
Türkiye map visualization
CSV downloads
turkey_provinces.geojson

Contains the geographical boundaries of Turkish provinces and is used for the interactive map.

requirements.txt

Contains the Python packages required to run the project.

sql/

Contains SQL scripts used to create and manage the PostgreSQL database structure.

.gitignore

Prevents unnecessary files and sensitive local configuration files from being uploaded to GitHub.

▶️ Running the Application

Run the Streamlit application with:

streamlit run app.py

After running the command, Streamlit will open the dashboard in your browser.

🔄 Data Flow
Open-Meteo API
       │
       ▼
    Python
       │
       ▼
    Pandas
       │
       ▼
   PostgreSQL
       │
       ▼
   Streamlit
       │
       ▼
Interactive Dashboard

For historical data:

Open-Meteo Archive API
          │
          ▼
    Historical Data
          │
          ▼
      PostgreSQL
          │
          ▼
       Analysis
          │
          ▼
 Charts + Maps + Tables
📥 CSV Export

The dashboard allows users to download analyzed weather data as CSV files.

This makes it possible to use the results for further analysis in applications such as:

Microsoft Excel
Pandas
Other data analysis tools
