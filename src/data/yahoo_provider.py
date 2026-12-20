import yfinance as yf

from data.instruments import INSTRUMENTS, INTERVAL, PERIOD


def fetch_prices(ticker):
    symbol = INSTRUMENTS[ticker]["symbol"]

    history = yf.Ticker(symbol).history(
        period=PERIOD,
        interval=INTERVAL,
        auto_adjust=False,
    )

    return history


def fetch_all_prices():
    prices = {}

    for ticker in INSTRUMENTS:
        prices[ticker] = fetch_prices(ticker)

    return prices