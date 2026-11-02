"""Compute climate statistics from daily weather data."""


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
