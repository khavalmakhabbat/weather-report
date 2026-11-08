"""Streamlit dashboard for the climate analysis of four cities."""

import streamlit as st

from weather_report.analysis import hot_days_per_year, summarize_cities
from weather_report.data import CITIES, load_city_weather
from weather_report.plots import (
    plot_anomalies,
    plot_monthly_heatmap,
    plot_seasonal_warming,
    plot_warming_stripes,
    plot_yearly_counts,
)

st.set_page_config(page_title="Climate dashboard", page_icon="🌡️", layout="wide")


@st.cache_data
def load_weather(cities):
    """Load the daily weather of the given cities (cached between reruns)."""
    return {city: load_city_weather(city) for city in cities}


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

weather = load_weather(tuple(selected))
summary = summarize_cities(weather)

# --- Main page ---
st.header("Temperature anomalies")
st.write("Difference between each year and the 1991-2020 average of the same city.")
st.pyplot(plot_anomalies(weather))

st.header("Warming stripes")
st.pyplot(plot_warming_stripes(weather))

st.header("Warming by season")
st.pyplot(plot_seasonal_warming(summary))

st.header("Monthly anomalies")
heatmap_city = st.selectbox("City", selected)
st.pyplot(plot_monthly_heatmap(weather[heatmap_city], heatmap_city))

threshold = st.sidebar.slider("Hot day threshold (°C)", 25, 40, 30)

st.header("Hot days")
st.pyplot(
    plot_yearly_counts(
        weather,
        hot_days_per_year,
        title=f"Days with maximum temperature above {threshold} °C",
        ylabel="Days per year",
        threshold=threshold,
    )
)
if st.sidebar.checkbox("Show summary table"):
    st.header("Summary table")
    st.dataframe(summary.round(2))
