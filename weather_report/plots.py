"""Plotting functions for the climate analysis."""

import matplotlib.pyplot as plt

from weather_report.analysis import (
    annual_precipitation,
    continentality,
    dry_days_per_year,
    frost_days_per_year,
    heavy_rain_days_per_year,
    hot_days_per_year,
    temperature_anomalies,
)


def plot_anomalies(weather):
    """
    Plot the yearly temperature anomalies of several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(temperature_anomalies(df), label=city)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_xlabel("Year")
    ax.set_ylabel("Anomaly vs 1991-2020 (°C)")
    ax.set_title("Yearly temperature anomalies")
    ax.legend()
    plt.close(fig)
    return fig


def plot_seasonal_warming(summary):
    """
    Plot the warming trend of each season as a grouped bar chart.

    Parameters
    ----------
    summary : pandas.DataFrame
        Summary table with one row per city, as returned by
        ``summarize_cities``.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one group of bars per city, one bar per season.
    """
    seasons = ["winter", "spring", "summer", "autumn"]
    data = summary[[f"{season}_warming_per_decade" for season in seasons]]
    data.columns = [season.capitalize() for season in seasons]

    fig, ax = plt.subplots(figsize=(10, 5))
    data.plot.bar(ax=ax)
    ax.set_xlabel("")
    ax.set_ylabel("Warming (°C per decade)")
    ax.set_title("Warming trend by season")
    ax.tick_params(axis="x", rotation=0)
    plt.close(fig)
    return fig


def plot_anomaly_bars(df, city):
    """
    Plot the yearly temperature anomalies of one city as bars.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data of the city.
    city : str
        City name, used in the title.

    Returns
    -------
    matplotlib.figure.Figure
        Red bars for years warmer than the 1991-2020 average, blue bars
        for colder years.
    """
    anomalies = temperature_anomalies(df)
    colors = ["red" if value > 0 else "blue" for value in anomalies]

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(anomalies.index, anomalies.values, color=colors)
    ax.set_xlabel("Year")
    ax.set_ylabel("Anomaly vs 1991-2020 (°C)")
    ax.set_title(f"Temperature anomalies, {city}")
    plt.close(fig)
    return fig


def plot_hot_days(weather, threshold):
    """
    Plot the number of hot days per year for several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.
    threshold : float
        Temperature in degrees Celsius above which a day counts as hot.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(hot_days_per_year(df, threshold), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel("Days per year")
    ax.set_title(f"Days with maximum temperature above {threshold} °C")
    ax.legend()
    plt.close(fig)
    return fig


def plot_frost_days(weather, threshold):
    """
    Plot the number of frost days per year for several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.
    threshold : float
        Temperature in degrees Celsius below which a day counts as frost.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(frost_days_per_year(df, threshold), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel("Days per year")
    ax.set_title(f"Days with minimum temperature below {threshold} °C")
    ax.legend()
    plt.close(fig)
    return fig


def plot_heavy_rain_days(weather, threshold):
    """
    Plot the number of heavy rain days per year for several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.
    threshold : float
        Daily precipitation in millimetres from which a day counts as
        heavy rain.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(heavy_rain_days_per_year(df, threshold), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel("Days per year")
    ax.set_title(f"Days with at least {threshold} mm of precipitation")
    ax.legend()
    plt.close(fig)
    return fig


def plot_dry_days(weather, threshold):
    """
    Plot the number of dry days per year for several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.
    threshold : float
        Daily precipitation in millimetres below which a day counts as dry.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(dry_days_per_year(df, threshold), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel("Days per year")
    ax.set_title(f"Days with less than {threshold} mm of precipitation")
    ax.legend()
    plt.close(fig)
    return fig


def plot_annual_precipitation(weather):
    """
    Plot the total precipitation of each year for several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(annual_precipitation(df), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel("Precipitation (mm)")
    ax.set_title("Annual precipitation")
    ax.legend()
    plt.close(fig)
    return fig


def plot_continentality(weather):
    """
    Plot the yearly range between the warmest and the coldest month.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(continentality(df), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel("Warmest minus coldest month (°C)")
    ax.set_title("Continentality")
    ax.legend()
    plt.close(fig)
    return fig
