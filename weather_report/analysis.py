"""Compute climate statistics from daily weather data."""

from scipy import stats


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
