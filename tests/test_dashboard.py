import json

import pandas as pd
import pytest

from analytics.performance import PERIOD_MONTHS
from app.callbacks import load_once, update_results
from app.dashboard import create_app
from app.layout import DEFAULT_PERIOD, PERIODS


def make_prices(days=262):
    dates = pd.bdate_range(end="2025-12-31", periods=days, name="date")
    return pd.DataFrame(
        {
            "V": [300.0 + day for day in range(days)],
            "MA": [500.0 + day for day in range(days)],
            "SP500": [6000.0 + day for day in range(days)],
        },
        index=dates,
    )


class FakeLoader:
    """Replace the Yahoo Finance download and count the calls."""

    def __init__(self, *results):
        self.results = list(results)
        self.calls = 0

    def __call__(self):
        self.calls += 1
        result = self.results.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


def get_text(content):
    """Convert Dash components to JSON to check the displayed texts."""
    parts = content if isinstance(content, list) else [content]
    return json.dumps([part.to_plotly_json() for part in parts], default=to_json)


def to_json(value):
    if hasattr(value, "to_plotly_json"):
        return value.to_plotly_json()
    return str(value)


def get_figure(content):
    chart_section = content[-1]
    return chart_section.children[-1].children.figure


def select_in_browser(app, period):
    """Send the same request as the browser when the period changes."""
    response = app.server.test_client().post(
        "/_dash-update-component",
        json={
            "output": "results.children",
            "outputs": {"id": "results", "property": "children"},
            "inputs": [{"id": "period", "property": "value", "value": period}],
            "changedPropIds": ["period.value"],
        },
    )
    assert response.status_code == 200
    return response.get_data(as_text=True)


def test_selector_uses_the_periods_of_the_analytics():
    assert list(PERIODS) == list(PERIOD_MONTHS)
    assert DEFAULT_PERIOD in PERIODS


@pytest.mark.parametrize("period", PERIODS)
def test_base_100_restarts_with_each_period(period):
    figure = get_figure(update_results(make_prices, period))

    assert len(figure.data) == 3
    assert all(curve.y[0] == pytest.approx(100.0) for curve in figure.data)


def test_dates_and_indicators_follow_the_period():
    one_month = get_text(update_results(make_prices, "1M"))
    three_months = get_text(update_results(make_prices, "3M"))

    # Visa goes from 539 to 561 in one month, from 495 to 561 in three
    assert "From 01 Dec 2025 to 31 Dec 2025" in one_month
    assert "+4.08%" in one_month
    assert "From 30 Sep 2025 to 31 Dec 2025" in three_months
    assert "+13.33%" in three_months


def test_units_are_displayed():
    text = get_text(update_results(make_prices, "1Y"))

    assert " pp" in text
    assert "quoted in USD" in text
    assert "quoted in points" in text


def test_prices_are_loaded_only_once():
    loader = FakeLoader(make_prices())
    app = create_app(loader)

    for period in PERIODS:
        assert "Performance comparison" in select_in_browser(app, period)

    assert loader.calls == 1


def test_failed_download_can_be_retried():
    loader = FakeLoader(ConnectionError("network details"), make_prices())
    app = create_app(loader)

    first = select_in_browser(app, "1Y")
    second = select_in_browser(app, "1Y")

    assert "could not be loaded from Yahoo Finance" in first
    assert "network details" not in first
    assert "Performance comparison" in second
    assert loader.calls == 2


def test_message_when_an_instrument_is_missing():
    load_prices = load_once(FakeLoader(ValueError("No data available for MA")))

    text = get_text(update_results(load_prices, "1Y"))

    assert "No data available for MA" in text


def test_message_when_the_period_has_not_enough_data():
    def load_two_prices():
        return make_prices(days=2)

    text = get_text(update_results(load_two_prices, "1M"))

    assert "At least three prices are needed" in text
    assert "Choose another period" in text
