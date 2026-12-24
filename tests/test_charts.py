import pandas as pd
import pytest

from app.charts import create_performance_chart


def make_prices():
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"])
    return pd.DataFrame(
        {
            "V": [300.0, 330.0, 297.0],
            "MA": [500.0, 525.0, 575.0],
            "SP500": [6000.0, 6300.0, 6600.0],
        },
        index=pd.DatetimeIndex(dates, name="date"),
    )


def test_chart_has_one_curve_per_instrument():
    figure = create_performance_chart(make_prices())

    names = [curve.name for curve in figure.data]
    assert names == ["Visa", "Mastercard", "S&P 500"]


def test_curves_are_in_base_100():
    visa, mastercard, sp500 = create_performance_chart(make_prices()).data

    assert list(visa.y) == pytest.approx([100.0, 110.0, 99.0])
    assert list(mastercard.y) == pytest.approx([100.0, 105.0, 115.0])
    assert list(sp500.y) == pytest.approx([100.0, 105.0, 110.0])


def test_dates_are_on_the_horizontal_axis():
    prices = make_prices()

    figure = create_performance_chart(prices)

    for curve in figure.data:
        assert pd.DatetimeIndex(curve.x).equals(pd.DatetimeIndex(prices.index))


def test_curves_have_different_colors():
    figure = create_performance_chart(make_prices())

    colors = {curve.line.color for curve in figure.data}
    assert len(colors) == 3


def test_axis_titles_and_hover():
    figure = create_performance_chart(make_prices())

    assert figure.layout.xaxis.title.text == "Date"
    assert figure.layout.yaxis.title.text == "Performance (base 100)"
    assert figure.layout.hovermode == "x unified"
    assert all("%{y" in curve.hovertemplate for curve in figure.data)
