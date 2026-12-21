import numpy as np
import pandas as pd
import pytest

from analytics import risk


def make_prices(values):
    dates = pd.bdate_range("2026-01-05", periods=len(values), name="date")
    return pd.DataFrame({"V": values, "MA": values, "SP500": values}, index=dates)


def test_annualized_volatility():
    prices = make_prices([100.0, 101.0, 99.99])

    result = risk.annualized_volatility(prices)

    # Daily returns are +1% and -1%, their sample std is 0.01 * sqrt(2)
    expected = 0.01 * np.sqrt(2) * np.sqrt(252)
    assert result["V"] == pytest.approx(expected)


def test_volatility_needs_three_prices():
    prices = make_prices([100.0, 101.0])

    with pytest.raises(ValueError, match="At least three prices"):
        risk.annualized_volatility(prices)


def test_drawdown():
    prices = make_prices([100.0, 120.0, 90.0, 130.0, 117.0])

    result = risk.drawdown(prices)

    assert result["V"].tolist() == pytest.approx([0.0, 0.0, -0.25, 0.0, -0.10])


def test_max_drawdown():
    prices = make_prices([100.0, 120.0, 90.0, 130.0, 117.0])

    result = risk.max_drawdown(prices)

    assert result["V"] == pytest.approx(-0.25)


def test_max_drawdown_needs_two_prices():
    prices = make_prices([100.0])

    with pytest.raises(ValueError, match="At least two prices"):
        risk.max_drawdown(prices)


def test_constant_prices_have_no_risk():
    prices = make_prices([100.0, 100.0, 100.0, 100.0])

    assert risk.annualized_volatility(prices)["V"] == pytest.approx(0.0)
    assert risk.max_drawdown(prices)["V"] == pytest.approx(0.0)


def test_rising_prices_have_no_drawdown():
    prices = make_prices([100.0, 105.0, 110.0, 120.0])

    assert risk.max_drawdown(prices)["V"] == pytest.approx(0.0)


def test_risk_does_not_depend_on_price_level():
    prices = make_prices([100.0, 120.0, 90.0, 130.0, 117.0])
    bigger_prices = prices * 50

    assert risk.annualized_volatility(bigger_prices)["V"] == pytest.approx(
        risk.annualized_volatility(prices)["V"]
    )
    assert risk.max_drawdown(bigger_prices)["V"] == pytest.approx(
        risk.max_drawdown(prices)["V"]
    )


def test_max_drawdown_is_between_minus_one_and_zero():
    prices = make_prices([100.0, 120.0, 90.0, 130.0, 117.0])

    result = risk.max_drawdown(prices)

    assert ((result <= 0) & (result >= -1)).all()
