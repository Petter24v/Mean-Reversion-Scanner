def meets_strategy(latest_close,sma200,bb_lower):
    """
    Checks whether the strategy criteria are met based on the latest closing price,
    the 200-day Simple Moving Average (SMA200), and the lower Bollinger Band.
    Returns True if all strategy criteria are met.
    Returns False otherwise.
    """
    if latest_close > sma200 and latest_close < bb_lower:
        return True
    else:
        return False