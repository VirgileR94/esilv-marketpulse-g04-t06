import logging

from dash import Dash

from analytics.alignment import load_aligned_prices
from app.layout import create_layout, create_message, create_results

logger = logging.getLogger(__name__)

LOADING_ERROR = (
    "The market data could not be loaded from Yahoo Finance. "
    "Check the internet connection and restart the application."
)


def create_content(load_prices):
    """Results of the dashboard, or a message if the data can't be used."""
    try:
        return create_results(load_prices())
    except ValueError as error:
        # The data and analytics functions explain the problem in the error
        return create_message(str(error))
    except Exception:
        # yfinance can raise many different network errors
        logger.exception("Unable to load the market data")
        return create_message(LOADING_ERROR)


def create_app(load_prices=load_aligned_prices):
    """Create the Dash application, ready to be started with app.run().

    load_prices is the function that returns the aligned prices. Another
    function can be given to run the dashboard without Yahoo Finance.
    """
    app = Dash(__name__, title="MarketPulse")
    app.layout = create_layout(create_content(load_prices))
    return app


if __name__ == "__main__":
    # From the project root: PYTHONPATH=src python -m app.dashboard
    create_app().run(debug=True)
