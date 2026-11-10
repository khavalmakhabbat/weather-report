"""Plotting functions for the climate analysis."""

import matplotlib.pyplot as plt

from weather_report.analysis import (
    hot_days_per_year,
    monthly_anomalies,
    temperature_anomalies,
)

MONTH_NAMES = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]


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


def plot_warming_stripes(weather):
    """
    Plot the temperature anomalies of each city as colored stripes.

    Each stripe is one year: blue for colder and red for warmer than the
    1991-2020 average. All cities share the same color scale.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one row of stripes per city.
    """
    fig, axes = plt.subplots(
        len(weather), 1, figsize=(10, 1.6 * len(weather)), squeeze=False
    )
    axes = axes[:, 0]
    for ax, (city, df) in zip(axes, weather.items()):
        anomalies = temperature_anomalies(df)
        image = ax.imshow(
            [anomalies.values],
            aspect="auto",
            cmap="RdBu_r",
            vmin=-2,
            vmax=2,
            extent=(anomalies.index[0] - 0.5, anomalies.index[-1] + 0.5, 0, 1),
        )
        ax.set_yticks([])
        ax.set_ylabel(city, rotation=0, ha="right", va="center")
    for ax in axes[:-1]:
        ax.set_xticks([])
    fig.colorbar(image, ax=list(axes), label="Anomaly (°C)")
    axes[0].set_title("Warming stripes, 1991-2025")
    plt.close(fig)
    return fig


def plot_yearly_counts(weather, count_function, title, ylabel, **kwargs):
    """
    Plot a yearly count (e.g. hot days) for several cities.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.
    count_function : callable
        Function returning a yearly count from daily data, for example
        ``hot_days_per_year``.
    title : str
        Title of the plot.
    ylabel : str
        Label of the vertical axis.
    **kwargs
        Extra arguments passed to ``count_function`` (e.g. ``threshold``).

    Returns
    -------
    matplotlib.figure.Figure
        Figure with one line per city.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    for city, df in weather.items():
        ax.plot(count_function(df, **kwargs), label=city)
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend()
    plt.close(fig)
    return fig


def plot_monthly_heatmap(df, city):
    """
    Plot the monthly temperature anomalies of one city as a heatmap.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data of the city.
    city : str
        City name, used in the title.

    Returns
    -------
    matplotlib.figure.Figure
        Heatmap with years on the horizontal axis and months on the
        vertical axis.
    """
    anomalies = monthly_anomalies(df)
    years = anomalies.index

    fig, ax = plt.subplots(figsize=(10, 5))
    image = ax.imshow(
        anomalies.T.values,
        aspect="auto",
        cmap="RdBu_r",
        vmin=-6,
        vmax=6,
        extent=(years[0] - 0.5, years[-1] + 0.5, 12.5, 0.5),
    )
    ax.set_yticks(range(1, 13))
    ax.set_yticklabels(MONTH_NAMES)
    ax.set_xlabel("Year")
    ax.set_title(f"Monthly temperature anomalies, {city}")
    fig.colorbar(image, ax=ax, label="Anomaly vs 1991-2020 (°C)")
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
