import statistics

def get_latest_closes(df,quantity):
    """
    Retrieves the latest closing prices from a DataFrame,as specified by the 'quantity' parameter.
    """
    latest_closes= df.iloc[-quantity:]["close"]
    return latest_closes

def calculate_sma200(df):
    """
    Calculates the 200-day Simple Moving Average (SMA) from a DataFrame.
    Returns None if there is insufficient data.
    """
    if len(df)>=200:
        latest_200_closes=get_latest_closes(df,200)
        return latest_200_closes.mean()


def calculate_bb_lower(df):
    """
    Calculates the lower Bollinger Band using a 20-day period and a standard deviation multiplier of 2.5.
    Returns None if there is insufficient data.
    """
    if len(df)>=20:
        latest_20_closes=get_latest_closes(df,20)
        sma20=latest_20_closes.mean()
        standard_deviation=statistics.pstdev(latest_20_closes)
        k=2.5
        bb_lower=sma20-(k*standard_deviation)
        return bb_lower


def calculate_performance150(df):
    """
    Calculates the percentage performance over the last 150 days from a DataFrame.
    Returns None if there is insufficient data.
    """
    if len(df)>=151:
        latest_close=df.iloc[-1]["close"]
        close_150_days_ago=df.iloc[-151]["close"]
        performance150=(latest_close-close_150_days_ago)/close_150_days_ago*100
        return performance150