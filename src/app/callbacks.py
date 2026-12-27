import logging
from functools import lru_cache
from threading import Lock

from dash import Input, Output

from analytics.performance import select_period
from app.layout import create_message, create_results

logger = logging.getLogger(__name__)

RETRY = "Reload the page to try again."
LOADING_ERROR = (
    "The market data could not be loaded from Yahoo Finance. "
    f"Check the internet connection. {RETRY}"
)


def load_once(load_prices):
    """Keep the prices in memory so they are downloaded only once.

    A failed download is not kept, so the next call tries again.
    """
    cached_load = lru_cache(maxsize=1)(load_prices)
    lock = Lock()

    def load():
        # Dash can run several callbacks at the same time
        with lock:
            return cached_load()

    return load


def update_results(load_prices, period):
    """Results for the selected period, or a message if there is a problem."""
    try:
        prices = load_prices()
    except ValueError as error:
        # The data functions explain the problem in the error
        return create_message(f"{error}. {RETRY}")
    except Exception:
        # yfinance can raise many different network errors
        logger.exception("Unable to load the market data")
        return create_message(LOADING_ERROR)

    try:
        return create_results(select_period(prices, period))
    except ValueError as error:
        return create_message(f"{error}. Choose another period.")


def register_callbacks(app, load_prices):
    """Update the results when the page opens and when the period changes."""

    @app.callback(Output("results", "children"), Input("period", "value"))
    def update_dashboard(period):
        return update_results(load_prices, period)
