"""Historical market data acquisition for QuantEdge."""

import pandas as pd
import yfinance as yf


def fetch_historical_data(
    symbol: str,
    start_date: str,
    end_date: str,
) -> pd.DataFrame:
    """Retrieve historical daily OHLCV data for a market symbol.

    Args:
        symbol: Stock or ETF ticker symbol.
        start_date: Inclusive start date in YYYY-MM-DD format.
        end_date: Exclusive end date in YYYY-MM-DD format.

    Returns:
        A DataFrame containing historical adjusted OHLCV data.

    Raises:
        ValueError: If no historical data is returned.
    """
    ticker = yf.Ticker(symbol.strip().upper())

    data = ticker.history(
        start=start_date,
        end=end_date,
        interval="1d",
        auto_adjust=True,
        actions=False,
    )

    if data.empty:
        raise ValueError(f"No historical data found for {symbol}.")

    return data
