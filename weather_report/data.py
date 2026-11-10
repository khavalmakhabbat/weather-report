"""Download and cache historical weather data from the Open-Meteo API."""

from pathlib import Path

import pandas as pd
import requests

API_URL = "https://archive-api.open-meteo.com/v1/archive"
DAILY_VARIABLES = ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"]
START_DATE = "1991-01-01"
END_DATE = "2025-12-31"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"

CITIES = {
    "Milan": (45.4642, 9.1900),
    "Astana": (51.17, 71.45),
    "Lisbon": (38.7223, -9.1393),
    "Dubai": (25.2048, 55.2708),
}


def fetch_weather_data(latitude, longitude, start_date=START_DATE, end_date=END_DATE):
    """
    Download daily weather data for one location from Open-Meteo.

    Parameters
    ----------
    latitude, longitude : float
        Coordinates of the location.
    start_date, end_date : str
        Period to download, in ``YYYY-MM-DD`` format.

    Returns
    -------
    pandas.DataFrame
        One row per day, with a ``time`` column and one column for each
        variable in ``DAILY_VARIABLES``.

    Raises
    ------
    RuntimeError
        If the data cannot be downloaded: no connection, a timeout or an
        error status from the server.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": ",".join(DAILY_VARIABLES),
        "timezone": "auto",
    }

    try:
        response = requests.get(API_URL, params=params, timeout=30)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Could not download the weather data: {error}")

    data = response.json()
    df = pd.DataFrame(data["daily"])
    df["time"] = pd.to_datetime(df["time"])
    return df


def add_columns(df):
    """
    Add the year, the month and the daily mean temperature to the daily data.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time``, ``temperature_2m_max`` and
        ``temperature_2m_min`` columns.

    Returns
    -------
    pandas.DataFrame
        The same table with the extra columns ``year``, ``month`` and
        ``temp_mean`` (the average of the daily maximum and minimum).
    """
    df["year"] = df["time"].dt.year
    df["month"] = df["time"].dt.month
    df["temp_mean"] = (df["temperature_2m_max"] + df["temperature_2m_min"]) / 2
    return df


def load_city_weather(city):
    """
    Load daily weather data for one city, using a local CSV cache.

    If ``data/<city>.csv`` exists it is read from disk; otherwise the data
    is downloaded from Open-Meteo and saved there first.

    Parameters
    ----------
    city : str
        Name of the city, one of the keys of ``CITIES``.

    Returns
    -------
    pandas.DataFrame
        One row per day, with a ``time`` column and the weather variables.

    Raises
    ------
    ValueError
        If the city is not in ``CITIES``.
    """
    if city not in CITIES:
        raise ValueError(f"Unknown city '{city}'. Choose from: {list(CITIES)}")

    path = DATA_DIR / f"{city.lower()}.csv"

    if path.exists():
        return add_columns(pd.read_csv(path, parse_dates=["time"]))

    latitude, longitude = CITIES[city]
    df = fetch_weather_data(latitude, longitude)
    DATA_DIR.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    return add_columns(df)


def save_summary(summary, filename="summary.csv"):
    """
    Save a summary table as a CSV file in the results directory.

    Parameters
    ----------
    summary : pandas.DataFrame
        Table to save, with the city names as index.
    filename : str
        Name of the output file.

    Returns
    -------
    pathlib.Path
        Path of the saved file.
    """
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / filename
    summary.to_csv(path)
    return path
