'''
IMPORTANT: Run this scanner only outside Nasdaq regular trading hours.
The program was specifically designed to run after market close and
does not automatically verify whether the market is closed.
'''


print("\n\nIMPORTANT: Run this scanner only outside Nasdaq regular trading hours.")
print("The program does not automatically check whether the market is closed.\n\n")
print("Starting...")

import MetaTrader5 as mt5
import mt5_data
import indicators as ind
import strategy
import russell1000_list
import pandas as pd
import sys


print("Connecting to MT5...")
if not mt5.initialize():
    print(f"MetaTrader 5 failed to initialize properly:{mt5.last_error()}")
    sys.exit()


summaries=[]
try:
    print("Retrieving Russell 1000 ticker list...")

    symbols=russell1000_list.russell1000_list()
    num_symbols= len(symbols)

    print("Fetching market data, calculating indicators, and evaluating strategy...")

    for symbol in symbols:
        df=mt5_data.get_dataframe(symbol,250)
        if df is None:
            continue

        num_df_rows=len(df)
        if num_df_rows == 0:
            continue

        if "close" not in df.columns:
            continue

        if df["close"].isna().any():
            continue

        if pd.api.types.is_numeric_dtype(df["close"]) is False:
            continue

        latest_close=df.iloc[-1]["close"]
        sma200=ind.calculate_sma200(df)
        bb_lower=ind.calculate_bb_lower(df)
        performance150=ind.calculate_performance150(df)

        if sma200 is None or bb_lower is None or performance150 is None:
            continue
 
        stock_summary={
            "symbol":symbol,
            "latest_close":latest_close,
            "sma200":sma200,
            "bb_lower":bb_lower,
            "performance150":performance150,
            "strategy":strategy.meets_strategy(latest_close,sma200,bb_lower)
        }

        summaries.append(stock_summary)

        num_summaries= len(summaries)
        if num_summaries == num_symbols*10//100:
            print("10% complete")
        elif num_summaries == num_symbols*20//100:
            print("20% complete")
        elif num_summaries == num_symbols*30//100:
            print("30% complete")
        elif num_summaries == num_symbols*40//100:
            print("40% complete")
        elif num_summaries == num_symbols*50//100:
            print("50% complete")
        elif num_summaries == num_symbols*60//100:
            print("60% complete")
        elif num_summaries == num_symbols*70//100:
            print("70% complete")
        elif num_summaries == num_symbols*80//100:
            print("80% complete")
        elif num_summaries ==num_symbols*90//100:
            print("90% complete")

finally:
    if len(summaries) >= len(symbols)*90//100:
        print("100% complete")
    mt5.shutdown()
    print("Connection closed...")


filtered_summaries=[]
for summary in summaries:
    if summary["strategy"] is True:
        filtered_summaries.append(summary)

print("Candidate table created...")

sorted_filtered_summaries=sorted(
    filtered_summaries,
    key=lambda summary: summary["performance150"],
    reverse=True
)

if len(sorted_filtered_summaries) == 0:
    print("No candidates found today.")

else:
    candidate_table= pd.DataFrame(sorted_filtered_summaries)
    candidate_table = candidate_table[
        [
            "symbol",
            "latest_close",
            "sma200",
            "bb_lower",
            "performance150"
        ]
    ].rename(columns={
        "symbol": "Company",
        "latest_close": "Latest Close",
        "sma200": "SMA200",
        "bb_lower": "BB Lower",
        "performance150": "150-Day Performance"
    })
    candidate_table = candidate_table.set_index("Company")

    print("Ready:")
    pd.set_option("display.max_columns", None)
    print(candidate_table)

print(f"\n\nSymbols in the list: {len(symbols)}")
print(f"Symbols analyzed: {len(summaries)}")
print(f"Candidates found: {len(filtered_summaries)}")