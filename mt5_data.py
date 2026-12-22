import pandas as pd
import MetaTrader5 as mt5


def get_dataframe(symbol,quantity):
    """
    Retrieves market data from MetaTrader 5 and converts it into a DataFrame
    containing the required data, ordered from most recent to oldest.
    The data consists of daily bars.
    The `symbol` parameter specifies the stock ticker symbol.
    The `quantity` parameter specifies the number of daily bars to retrieve.
    Returns None if MetaTrader 5 returns None, before creating the DataFrame.
    """
    
    result=mt5.copy_rates_from_pos(
        symbol,
        mt5.TIMEFRAME_D1,
        0,
        quantity
    )
    
    if result is None:
        return None
    

    df=pd.DataFrame(result)
    df=df.drop(columns=["open","high","low","tick_volume","spread","real_volume"])
    df["time"]=pd.to_datetime(df["time"],unit="s")
    df=df.rename(columns={"time":"date"})
    df=df.set_index("date")

    return df