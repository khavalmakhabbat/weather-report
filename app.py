"""Streamlit dashboard for the climate analysis of four cities."""

import streamlit as st

from weather_report.analysis import summarize_cities
from weather_report.data import CITIES, load_city_weather
from weather_report.plots import (
    plot_anomalies,
    plot_anomaly_bars,
    plot_hot_days,
    plot_seasonal_warming,
)

st.set_page_config(page_title="Climate dashboard", page_icon="🌡️", layout="wide")


@st.cache_data
def load_weather(city):
    """Load the daily weather of one city (cached between reruns)."""
    return load_city_weather(city)


st.title("🌡️ How has the climate changed since 1991?")
st.write(
    "Daily weather of four cities from the Open-Meteo reanalysis archive, "
    "1991-2025. Choose the cities in the sidebar."
)

# --- Sidebar ---
st.sidebar.header("Settings")
selected = st.sidebar.multiselect("Cities", list(CITIES), default=["Milan", "Astana"])
if not selected:
    st.warning("Select at least one city in the sidebar.")
    st.stop()
threshold = st.sidebar.slider("Hot day threshold (°C)", 25, 40, 30)

weather = {city: load_weather(city) for city in selected}
summary = summarize_cities(weather)

# --- Main page ---
st.header("Temperature anomalies")
st.write("Difference between each year and the 1991-2020 average of the same city.")
st.pyplot(plot_anomalies(weather))

st.header("Anomalies of one city")
bars_city = st.selectbox("City", selected)
st.pyplot(plot_anomaly_bars(weather[bars_city], bars_city))

st.header("Warming by season")
st.pyplot(plot_seasonal_warming(summary))

st.header("Hot days")
st.pyplot(plot_hot_days(weather, threshold))

if st.sidebar.checkbox("Show summary table"):
    st.header("Summary table")
    st.dataframe(summary.round(2))
