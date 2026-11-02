"""Plotting functions for the climate analysis."""

import matplotlib.pyplot as plt

from weather_report.analysis import temperature_anomalies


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
