# Stock Scanner — Project Description

## 1. Overview

The Stock Scanner is a Python-based market analysis tool designed to identify stocks that meet a specific set of technical conditions derived from a quantitative mean reversion trading strategy.

Its primary purpose is to automate the analysis of a large stock universe, identify potential trading opportunities according to predefined mathematical criteria, and rank the resulting candidates based on their historical price performance.

The scanner retrieves historical market data through MetaTrader 5 (MT5), calculates the required technical indicators, evaluates each stock against the strategy's conditions, and generates an organized table containing the qualifying stocks.

It is designed as an analytical and screening tool. It does not execute trades or manage open positions.

## 2. Relationship with the Underlying Trading Strategy

The scanner originates from a systematic mean reversion strategy.

The underlying strategy is based on the principle that stock prices can temporarily move significantly below their recent average, creating potential opportunities for a price recovery.

However, the strategy incorporates an additional trend filter to distinguish between temporary pullbacks and stocks that are already trading below their longer-term trend.

It combines three technical measurements:

- **200-day Simple Moving Average (SMA200):** Used to identify the stock's longer-term price trend.
- **20-day Bollinger Bands:** Used to identify unusually low prices relative to recent price movements.
- **150-day Price Performance:** Used to measure the stock's medium-term historical performance and prioritize candidates.

The strategy is designed to identify stocks that remain above their 200-day moving average while trading below the lower Bollinger Band.

The broader trading strategy has a maximum intended holding period of 10 days. However, the scanner itself does not manage holding periods, entries, exits, or open positions.

## 3. Stock Selection Criteria

The scanner evaluates each stock using its daily closing prices.

A stock qualifies as a candidate only when both of the following conditions are satisfied:

**Condition 1 — Long-term trend**

The latest closing price must be greater than the 200-day Simple Moving Average.

\[
Close > SMA_{200}
\]

**Condition 2 — Mean reversion signal**

The latest closing price must be below the lower Bollinger Band.

\[
Close < BB_{Lower}
\]

Both conditions must be satisfied simultaneously.

### Technical Indicator Calculations

**SMA200 — 200-day Simple Moving Average**

Calculated as the arithmetic mean of the last 200 daily closing prices.

**Lower Bollinger Band — BB(20, 2.5)**

The lower Bollinger Band is calculated using a 20-day moving average and a multiplier of 2.5 standard deviations.

\[
BB_{Lower}=SMA_{20}-(2.5\times\sigma_{20})
\]

The standard deviation is calculated using the population standard deviation.

**Performance150 — 150-day Price Performance**

Measures the percentage change between the latest closing price and the closing price 150 trading sessions earlier.

\[
Performance_{150}=
\frac{Close_{Latest}-Close_{150\ Days\ Ago}}
{Close_{150\ Days\ Ago}}\times100
\]

The scanner calculates these indicators directly from the historical closing-price data retrieved from MT5.

## 4. Stock Universe and Market Data

The scanner uses a Russell 1000 ticker list as its initial stock universe.

The list is loaded from a CSV file and contains 1,024 tickers after the implemented filtering procedures.

Market data is retrieved through the MetaTrader 5 Python integration, using the symbols available through the connected MT5 trading environment.

For each symbol, the program requests 250 daily candles.

Only the daily closing prices are retained for the calculations. Open, high, low, tick volume, spread, and real volume are discarded because they are not required by the strategy.

The scanner does not require every ticker in the Russell 1000 list to be available through MT5. Symbols for which valid historical data cannot be retrieved or processed are skipped automatically.

## 5. Program Workflow

The scanner follows a sequential processing workflow:

**1. Initialization**

The program establishes a connection with the MetaTrader 5 terminal.

**2. Stock Universe Loading**

The Russell 1000 ticker list is loaded from the CSV file.

**3. Historical Data Retrieval**

For each ticker, the program requests 250 daily candles from MT5.

**4. Data Validation**

Before processing a symbol, the scanner checks that:

- MT5 returned valid data.
- The resulting DataFrame is not empty.
- The closing-price column exists.
- The closing prices do not contain missing values.
- The closing-price column has a numeric data type.
- Sufficient historical data is available to calculate all required indicators.

Symbols that fail the required checks are skipped.

**5. Indicator Calculation**

The program calculates:

- SMA200.
- Lower Bollinger Band (20, 2.5).
- Performance150.

**6. Strategy Evaluation**

The latest closing price is compared with the SMA200 and the lower Bollinger Band.

Each successfully processed symbol receives a Boolean strategy result:

- `True`: Both conditions are satisfied.
- `False`: At least one condition is not satisfied.

**7. Candidate Filtering**

Only stocks with a `True` strategy result are retained.

**8. Candidate Ranking**

Qualifying stocks are sorted in descending order according to their Performance150.

The stocks with the highest 150-day percentage performance appear first.

**9. Results Presentation**

The program generates a table containing the qualifying stocks and their corresponding indicator values.

**10. Shutdown**

The MT5 connection is closed after the data-processing stage.

## 6. Output

The final output is a ranked table containing only the stocks that satisfy the strategy's conditions.

The table includes:

| Column | Description |
|---|---|
| Company | Stock ticker |
| Last Close | Latest daily closing price |
| SMA200 | 200-day Simple Moving Average |
| BB Lower | Lower Bollinger Band |
| Performance150 | Percentage price performance over 150 trading sessions |

Candidates are ranked from highest to lowest Performance150.

If no stocks satisfy the strategy, the program reports that no candidates have been found for that session.

The scanner also reports diagnostic information, including:

- Total number of symbols in the input list.
- Number of successfully processed symbols.
- Number of qualifying candidates.

This information helps distinguish between a session with no valid trading candidates and potential problems with market-data availability.

## 7. Operating Requirements and Limitations

The scanner is designed to be executed only after the regular Nasdaq trading session has closed.

This requirement is important because MT5 may return the latest daily candle even when that candle is still forming. Running the program while the regular session is open could therefore introduce incomplete closing-price data into the calculations.

The program displays a warning about this requirement, but it does not automatically verify whether the market is closed.

Additional limitations:

- The scanner depends on the historical market data and symbol availability provided by the connected MT5 environment.
- Its Russell 1000 ticker list is based on an ETF holdings file and may not exactly match the official index composition at every point in time.
- The scanner identifies stocks that satisfy predefined technical conditions; it does not predict future price movements.
- It does not place orders, calculate position sizes, manage risk, or monitor open positions.
- It does not automatically verify the profitability of the underlying strategy.

## 8. Project Objective

The objective of this project is to automate the stock-screening and candidate-ranking process of a predefined quantitative mean reversion strategy.

By processing a large stock universe through a consistent set of mathematical conditions, the scanner reduces the need for manual chart inspection and provides a structured list of stocks for further analysis.

The program is intended to serve as the analytical foundation for the broader trading system, with a clear separation between market-data retrieval, indicator calculations, strategy evaluation, and results presentation.
