import pandas as pd
import yfinance as yf

from data.instruments import INSTRUMENTS, INTERVAL, PERIOD


def normalize_prices(history, ticker):
    if history.empty:
        raise ValueError(f"No data available for {ticker}")

    if "Close" not in history.columns:
        raise ValueError(f"Missing closing prices for {ticker}")

    prices = history[["Close"]].copy()

    prices.columns = ["close"]
    prices.index = prices.index.strftime("%Y-%m-%d")
    prices.index.name = "date"

    prices["close"] = pd.to_numeric(prices["close"], errors="coerce")
    prices = prices.dropna()
    prices = prices.sort_index()

    if len(prices) < 2:
        raise ValueError(f"Not enough valid prices for {ticker}")

    return prices


def fetch_prices(ticker):
    if ticker not in INSTRUMENTS:
        raise ValueError(f"Unknown ticker: {ticker}")

    symbol = INSTRUMENTS[ticker]["symbol"]

    history = yf.Ticker(symbol).history(
        period=PERIOD,
        interval=INTERVAL,
        auto_adjust=False,
    )

    return normalize_prices(history, ticker)


def fetch_all_prices():
    prices = {}

    for ticker in INSTRUMENTS:
        prices[ticker] = fetch_prices(ticker)

    return prices
