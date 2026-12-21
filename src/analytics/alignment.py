import pandas as pd

from data.instruments import INSTRUMENTS
from data.yahoo_provider import fetch_all_prices

TICKERS = list(INSTRUMENTS)
MIN_COMMON_DATES = 2


def align_prices(prices):
    """
    Put the closing prices of V, MA and SP500 in one DataFrame
    Only the dates available for the three instruments are kept
    The index is converted to datetime so the dashboard can select periods.
    """
    columns = {}

    for ticker in TICKERS:
        if ticker not in prices:
            raise ValueError(f"Missing data for {ticker}")

        data = prices[ticker]

        if "close" not in data.columns:
            raise ValueError(f"Missing closing prices for {ticker}")

        close = data["close"].copy()
        close.index = pd.to_datetime(close.index)
        columns[ticker] = close

    # An inner join keeps only the dates present in all three series
    aligned = pd.concat(columns, axis=1, join="inner")

    # We never fill missing prices, we remove the whole date instead
    aligned = aligned.dropna()
    aligned = aligned.sort_index()
    aligned.index.name = "date"

    if len(aligned) < MIN_COMMON_DATES:
        raise ValueError("Not enough common dates for V, MA and SP500")

    if (aligned <= 0).any().any():
        raise ValueError("Prices must be strictly positive")

    return aligned


def load_aligned_prices():
    """Download the market data and align it on common trading dates."""
    prices = fetch_all_prices()
    return align_prices(prices)
