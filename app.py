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
hot_threshold = st.sidebar.slider("Hot day threshold (°C)", 25, 40, 30)
frost_threshold = st.sidebar.slider("Frost day threshold (°C)", -25, 5, 0)
rain_threshold = st.sidebar.slider("Heavy rain threshold (mm)", 5, 60, 20)
dry_threshold = st.sidebar.slider("Dry day threshold (mm)", 0.1, 5.0, 1.0, step=0.1)
weather = {city: load_weather(city) for city in selected}
summary = summarize_cities(weather)

# --- Main page ---
st.header("Temperature anomalies")
st.write("Difference between each year and the 1991-2020 average of the same city.")
st.pyplot(plot_anomalies(weather))

st.header("Anomalies of one city")
st.write(
    "Red bars are years warmer than the 1991-2020 average of the city, blue bars are colder years."
)
bars_city = st.selectbox("City", selected)
st.pyplot(plot_anomaly_bars(weather[bars_city], bars_city))

st.header("Warming by season")
st.write("Warming trend per decade for each season, from the summary table.")
st.pyplot(plot_seasonal_warming(summary))


st.header("Hot days")
st.write(
    "Number of days per year with a maximum temperature above the hot threshold chosen in the sidebar."
)
st.pyplot(plot_hot_days(weather, hot_threshold))

st.header("Frost days")
st.write(
    "Number of days per year with a minimum temperature below the frost threshold."
)
st.pyplot(plot_frost_days(weather, frost_threshold))

st.header("Heavy rain days")
st.write("Number of days per year with at least the chosen amount of precipitation.")
st.pyplot(plot_heavy_rain_days(weather, rain_threshold))
st.header("Dry days")
st.write("Number of days per year with less precipitation than the chosen threshold.")
st.pyplot(plot_dry_days(weather, dry_threshold))

st.header("Annual precipitation")
st.write("Total precipitation of each year, in millimetres.")
st.pyplot(plot_annual_precipitation(weather))

st.header("Continentality")
st.write("Mean temperature of the warmest month minus the coldest month of each year.")
st.pyplot(plot_continentality(weather))

if st.sidebar.checkbox("Show summary table"):
    st.header("Summary table")
    st.dataframe(summary.round(2))
