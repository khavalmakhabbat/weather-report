"""Compute climate statistics from daily weather data."""

import pandas as pd
from scipy import stats

SEASONS = {
    12: "Winter",
    1: "Winter",
    2: "Winter",
    3: "Spring",
    4: "Spring",
    5: "Spring",
    6: "Summer",
    7: "Summer",
    8: "Summer",
    9: "Autumn",
    10: "Autumn",
    11: "Autumn",
}


def annual_mean_temperature(df):
    """
    Compute the mean temperature of each year.

    The daily mean temperature is approximated as the average of the daily
    maximum and minimum.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time``, ``temperature_2m_max`` and
        ``temperature_2m_min`` columns.

    Returns
    -------
    pandas.Series
        Mean temperature in degrees Celsius, indexed by year.
    """
    daily_mean = (df["temperature_2m_max"] + df["temperature_2m_min"]) / 2
    return daily_mean.groupby(df["time"].dt.year).mean()


def temperature_anomalies(df, baseline_start=1991, baseline_end=2020):
    """
    Compute yearly temperature anomalies relative to a baseline period.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data, as accepted by ``annual_mean_temperature``.
    baseline_start, baseline_end : int
        First and last year of the baseline period (inclusive).

    Returns
    -------
    pandas.Series
        Difference in degrees Celsius between each year's mean temperature
        and the baseline mean, indexed by year.
    """
    annual = annual_mean_temperature(df)
    baseline = annual.loc[baseline_start:baseline_end].mean()
    return annual - baseline


def linear_trend(series):
    """
    Fit a linear trend to a yearly time series.

    Parameters
    ----------
    series : pandas.Series
        Values indexed by year, e.g. the output of ``temperature_anomalies``.

    Returns
    -------
    tuple of float
        Slope in degrees Celsius per decade and the p-value of the fit.
    """
    result = stats.linregress(series.index, series.values)
    return result.slope * 10, result.pvalue


def seasonal_mean_temperature(df):
    """
    Compute the mean temperature of each season of each year.

    Winter of year Y is December of year Y-1 plus January and February of
    year Y. Incomplete winters at the edges of the data are dropped, so the
    result covers 1992-2025.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data, as accepted by ``annual_mean_temperature``.

    Returns
    -------
    pandas.DataFrame
        Mean temperature in degrees Celsius, indexed by year, with one
        column per season (Winter, Spring, Summer, Autumn).
    """
    daily_mean = (df["temperature_2m_max"] + df["temperature_2m_min"]) / 2
    month = df["time"].dt.month
    season = month.map(SEASONS).rename("season")
    season_year = (df["time"].dt.year + (month == 12)).rename("year")
    table = daily_mean.groupby([season_year, season]).mean().unstack()
    return table.loc[1992:2025, ["Winter", "Spring", "Summer", "Autumn"]]


def hot_days_per_year(df, threshold=30):
    """
    Count the days per year with a maximum temperature above a threshold.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time`` and ``temperature_2m_max`` columns.
    threshold : float
        Temperature in degrees Celsius above which a day counts as hot.

    Returns
    -------
    pandas.Series
        Number of hot days, indexed by year.
    """
    is_hot = df["temperature_2m_max"] > threshold
    return is_hot.groupby(df["time"].dt.year).sum()


def frost_days_per_year(df, threshold=0):
    """
    Count the days per year with a minimum temperature below a threshold.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time`` and ``temperature_2m_min`` columns.
    threshold : float
        Temperature in degrees Celsius below which a day counts as frost.

    Returns
    -------
    pandas.Series
        Number of frost days, indexed by year.
    """
    is_frost = df["temperature_2m_min"] < threshold
    return is_frost.groupby(df["time"].dt.year).sum()


def heavy_rain_days_per_year(df, threshold=20):
    """
    Count the days per year with precipitation of at least a threshold.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time`` and ``precipitation_sum`` columns.
    threshold : float
        Daily precipitation in millimetres from which a day counts as
        heavy rain.

    Returns
    -------
    pandas.Series
        Number of heavy rain days, indexed by year.
    """
    is_heavy = df["precipitation_sum"] >= threshold
    return is_heavy.groupby(df["time"].dt.year).sum()


def annual_precipitation(df):
    """
    Compute the total precipitation of each year.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time`` and ``precipitation_sum`` columns.

    Returns
    -------
    pandas.Series
        Total precipitation in millimetres, indexed by year.
    """
    return df["precipitation_sum"].groupby(df["time"].dt.year).sum()


def dry_days_per_year(df, threshold=1):
    """
    Count the days per year with precipitation below a threshold.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data with ``time`` and ``precipitation_sum`` columns.
    threshold : float
        Daily precipitation in millimetres below which a day counts as dry.

    Returns
    -------
    pandas.Series
        Number of dry days, indexed by year.
    """
    is_dry = df["precipitation_sum"] < threshold
    return is_dry.groupby(df["time"].dt.year).sum()


def continentality(df):
    """
    Compute the yearly range between the warmest and the coldest month.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data, as accepted by ``annual_mean_temperature``.

    Returns
    -------
    pandas.Series
        Difference in degrees Celsius between the mean temperature of the
        warmest and of the coldest month, indexed by year.
    """
    daily_mean = (df["temperature_2m_max"] + df["temperature_2m_min"]) / 2
    year = df["time"].dt.year
    month = df["time"].dt.month
    monthly = daily_mean.groupby([year, month]).mean().unstack()
    return monthly.max(axis=1) - monthly.min(axis=1)


def summarize_city(df):
    """
    Collect the main climate indicators of one city in a single row.

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data of one city.

    Returns
    -------
    pandas.Series
        Trends in units per decade (warming for the whole year and for each
        season, hot, frost, heavy rain and dry days, annual precipitation)
        and the mean continentality in degrees Celsius.
    """
    summary = {}

    slope, p_value = linear_trend(temperature_anomalies(df))
    summary["warming_per_decade"] = slope
    summary["warming_p_value"] = p_value

    seasonal = seasonal_mean_temperature(df)
    for season in seasonal.columns:
        summary[f"{season.lower()}_warming_per_decade"] = linear_trend(
            seasonal[season]
        )[0]

    indicators = {
        "hot_days": hot_days_per_year,
        "frost_days": frost_days_per_year,
        "heavy_rain_days": heavy_rain_days_per_year,
        "dry_days": dry_days_per_year,
        "precipitation_mm": annual_precipitation,
    }
    for name, function in indicators.items():
        summary[f"{name}_per_decade"] = linear_trend(function(df))[0]

    summary["continentality_mean"] = continentality(df).mean()
    return pd.Series(summary)


def summarize_cities(weather):
    """
    Build the summary table with one row per city.

    Parameters
    ----------
    weather : dict
        Mapping from city name to its daily weather ``DataFrame``.

    Returns
    -------
    pandas.DataFrame
        One row per city, one column per indicator.
    """
    return pd.DataFrame({city: summarize_city(df) for city, df in weather.items()}).T


def monthly_anomalies(df, baseline_start=1991, baseline_end=2020):
    """
    Compute the temperature anomaly of each month of each year.

    Each month is compared with the average of the same calendar month
    in the baseline period (for example, every January with the mean
    January of 1991-2020).

    Parameters
    ----------
    df : pandas.DataFrame
        Daily weather data, as accepted by ``annual_mean_temperature``.
    baseline_start, baseline_end : int
        First and last year of the baseline period (inclusive).

    Returns
    -------
    pandas.DataFrame
        Anomalies in degrees Celsius, with years as rows and months
        (1-12) as columns.
    """
    daily_mean = (df["temperature_2m_max"] + df["temperature_2m_min"]) / 2
    year = df["time"].dt.year
    month = df["time"].dt.month
    monthly = daily_mean.groupby([year, month]).mean().unstack()
    baseline = monthly.loc[baseline_start:baseline_end].mean()
    return monthly - baseline
