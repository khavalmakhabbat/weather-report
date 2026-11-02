"""Download and cache historical weather data from the Open-Meteo API."""

from pathlib import Path

import pandas as pd
import requests

API_URL = "https://archive-api.open-meteo.com/v1/archive"
DAILY_VARIABLES = ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"]
START_DATE = "1991-01-01"
END_DATE = "2025-12-31"
DATA_DIR = Path("data")

CITIES = {
    "Milan": (45.4642, 9.1900),
    "Astana": (51.17, 71.45),
    "Lisbon": (38.7223, -9.1393),
    "Dubai": (25.2048, 55.2708),
}