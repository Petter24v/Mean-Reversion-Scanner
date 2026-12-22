import pandas as pd

def russell1000_list():
    """
    Retrieves the tickers from a CSV file corresponding to the holdings
    of an ETF that tracks the Russell 1000.
    Several filters have been applied to make the resulting list
    resemble the Russell 1000 as closely as possible.
    """
    df=pd.read_csv("russell1000_ETF.csv",skiprows=9)
    df=df[df["Asset Class"] == "Equity"]
    df = df[~df["Name"].str.contains("WHEN ISSUED", case=False, na=False)]
    russell1000_list=list(df["Ticker"])
    return russell1000_list