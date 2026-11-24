"""Streamlit dashboard for the climate analysis of four cities."""

import streamlit as st

from weather_report.analysis import summarize_cities
from weather_report.data import CITIES, load_city_weather
from weather_report.plots import (
    plot_annual_precipitation,
    plot_anomalies,
    plot_anomaly_bars,
    plot_continentality,
    plot_dry_days,
    plot_frost_days,
    plot_heavy_rain_days,
    plot_hot_days,
    plot_seasonal_warming,
)

ANALYSES = [
    "Temperature anomalies",
    "Anomalies of one city",
    "Warming by season",
    "Hot days",
    "Frost days",
    "Heavy rain days",
    "Dry days",
    "Annual precipitation",
    "Continentality",
]

st.set_page_config(page_title="Climate dashboard", page_icon="🌡️", layout="wide")


@st.cache_data
def load_weather(city):
    """Load the daily weather of one city (cached between reruns)."""
    return load_city_weather(city)


st.title("🌡️ How has the climate changed since 1991?")
st.write(
    "Daily weather of four cities from the Open-Meteo reanalysis archive, "
    "1991-2025. Choose the cities and the analysis in the sidebar."
)

# --- Sidebar ---
st.sidebar.header("Settings")
selected = st.sidebar.multiselect("Cities", list(CITIES), default=["Milan", "Astana"])
if not selected:
    st.warning("Select at least one city in the sidebar.")
    st.stop()
analysis = st.sidebar.selectbox("Analysis", ANALYSES)

weather = {city: load_weather(city) for city in selected}
summary = summarize_cities(weather)

# --- Main page: only the chosen analysis ---
st.header(analysis)

if analysis == "Temperature anomalies":
    st.write("Difference between each year and the 1991-2020 average of the same city.")
    st.pyplot(plot_anomalies(weather))

elif analysis == "Anomalies of one city":
    st.write(
        "Red bars are years warmer than the 1991-2020 average, blue bars are colder."
    )
    bars_city = st.sidebar.selectbox("City", selected)
    st.pyplot(plot_anomaly_bars(weather[bars_city], bars_city))

elif analysis == "Warming by season":
    st.write("Warming trend per decade for each season, from the summary table.")
    st.pyplot(plot_seasonal_warming(summary))

elif analysis == "Hot days":
    st.write("Days per year with a maximum temperature above the chosen threshold.")
    hot_threshold = st.sidebar.slider("Hot day threshold (°C)", 25, 40, 30)
    st.pyplot(plot_hot_days(weather, hot_threshold))

elif analysis == "Frost days":
    st.write("Days per year with a minimum temperature below the chosen threshold.")
    frost_threshold = st.sidebar.slider("Frost day threshold (°C)", -25, 5, 0)
    st.pyplot(plot_frost_days(weather, frost_threshold))

elif analysis == "Heavy rain days":
    st.write("Days per year with at least the chosen amount of precipitation.")
    rain_threshold = st.sidebar.slider("Heavy rain threshold (mm)", 5, 60, 20)
    st.pyplot(plot_heavy_rain_days(weather, rain_threshold))

elif analysis == "Dry days":
    st.write("Days per year with less precipitation than the chosen threshold.")
    dry_threshold = st.sidebar.slider("Dry day threshold (mm)", 0.1, 5.0, 1.0, step=0.1)
    st.pyplot(plot_dry_days(weather, dry_threshold))

elif analysis == "Annual precipitation":
    st.write("Total precipitation of each year, in millimetres.")
    st.pyplot(plot_annual_precipitation(weather))

elif analysis == "Continentality":
    st.write(
        "Mean temperature of the warmest month minus the coldest month of each year."
    )
    st.pyplot(plot_continentality(weather))

if st.sidebar.checkbox("Show summary table"):
    st.header("Summary table")
    st.dataframe(summary.round(2))
