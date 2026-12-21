import pandas as pd
import pytest

from analytics import performance


def make_prices():
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"])
    prices = pd.DataFrame(
        {
            "V": [100.0, 110.0, 99.0],
            "MA": [200.0, 210.0, 230.0],
            "SP500": [100.0, 105.0, 110.0],
        },
        index=dates,
    )
    prices.index.name = "date"
    return prices


def make_long_prices():
    dates = pd.bdate_range("2025-01-01", "2025-12-31", name="date")
    values = range(1, len(dates) + 1)
    return pd.DataFrame({"V": values, "MA": values, "SP500": values}, index=dates)


def test_select_one_month():
    prices = make_long_prices()

    result = performance.select_period(prices, "1M")

    assert result.index[0] >= pd.Timestamp("2025-11-30")
    assert result.index[-1] == pd.Timestamp("2025-12-31")


def test_longer_period_has_more_dates():
    prices = make_long_prices()

    one_month = performance.select_period(prices, "1M")
    six_months = performance.select_period(prices, "6M")
    one_year = performance.select_period(prices, "1Y")

    assert len(one_month) < len(six_months) < len(one_year)
    assert len(one_year) == len(prices)


def test_unknown_period():
    with pytest.raises(ValueError, match="Unknown period"):
        performance.select_period(make_prices(), "2Y")


def test_not_enough_data_in_period():
    prices = make_prices().iloc[:1]

    with pytest.raises(ValueError, match="Not enough data"):
        performance.select_period(prices, "1M")


def test_daily_returns():
    result = performance.daily_returns(make_prices())

    assert len(result) == 2
    assert result["V"].tolist() == pytest.approx([0.10, -0.10])
    assert result["SP500"].iloc[0] == pytest.approx(0.05)


def test_cumulative_performance():
    result = performance.cumulative_performance(make_prices())

    assert result["V"].tolist() == pytest.approx([0.0, 0.10, -0.01])
    assert result["MA"].iloc[-1] == pytest.approx(0.15)


def test_base_100():
    result = performance.base_100(make_prices())

    assert result.iloc[0].tolist() == [100.0, 100.0, 100.0]
    assert result["V"].tolist() == pytest.approx([100.0, 110.0, 99.0])
    assert result["MA"].iloc[-1] == pytest.approx(115.0)


def test_base_100_starts_at_selected_period():
    prices = make_prices().iloc[1:]

    result = performance.base_100(prices)

    assert result.iloc[0].tolist() == [100.0, 100.0, 100.0]
    assert result["V"].iloc[-1] == pytest.approx(90.0)


def test_total_performance():
    result = performance.total_performance(make_prices())

    assert result["V"] == pytest.approx(-0.01)
    assert result["MA"] == pytest.approx(0.15)
    assert result["SP500"] == pytest.approx(0.10)


def test_relative_performance():
    result = performance.relative_performance(make_prices())

    assert result.index.tolist() == ["V", "MA"]
    assert result["V"] == pytest.approx(-11.0)
    assert result["MA"] == pytest.approx(5.0)
