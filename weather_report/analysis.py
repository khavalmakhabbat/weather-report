"""Compute climate statistics from daily weather data."""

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
