from dash import Dash

from analytics.alignment import load_aligned_prices
from app.callbacks import load_once, register_callbacks
from app.layout import create_layout


def create_app(load_prices=load_aligned_prices):
    """Create the Dash application, ready to be started with app.run().

    load_prices is the function that returns the aligned prices. Another
    function can be given to run the dashboard without Yahoo Finance.
    """
    app = Dash(__name__, title="MarketPulse")
    app.layout = create_layout()
    register_callbacks(app, load_once(load_prices))
    return app


if __name__ == "__main__":
    # From the project root: PYTHONPATH=src python -m app.dashboard
    create_app().run(debug=True)
