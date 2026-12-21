import pandas as pd
import pytest

from analytics.alignment import align_prices, load_aligned_prices


def make_prices(dates, values):
    data = pd.DataFrame({"close": values}, index=dates)
    data.index.name = "date"
    return data


def sample_prices():
    return {
        "V": make_prices(
            ["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"],
            [300.0, 303.0, 306.0, 309.0],
        ),
        "MA": make_prices(
            ["2026-01-05", "2026-01-06", "2026-01-08"],
            [500.0, 505.0, 510.0],
        ),
        "SP500": make_prices(
            ["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"],
            [6000.0, 6010.0, 6020.0, 6030.0],
        ),
    }


def test_keep_common_dates():
    result = align_prices(sample_prices())

    expected_dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-08"])

    assert result.index.equals(pd.DatetimeIndex(expected_dates, name="date"))
    assert result.loc["2026-01-08", "V"] == 309.0
    assert result.loc["2026-01-08", "MA"] == 510.0


def test_columns_and_index():
    result = align_prices(sample_prices())

    assert result.columns.tolist() == ["V", "MA", "SP500"]
    assert isinstance(result.index, pd.DatetimeIndex)
    assert result.index.name == "date"


def test_dates_are_sorted():
    prices = sample_prices()
    prices["V"] = prices["V"].iloc[::-1]

    result = align_prices(prices)

    assert result.index.is_monotonic_increasing


def test_missing_values_are_removed():
    prices = sample_prices()
    prices["SP500"].loc["2026-01-06", "close"] = None

    result = align_prices(prices)

    assert pd.Timestamp("2026-01-06") not in result.index
    assert not result.isna().any().any()


def test_missing_instrument():
    prices = sample_prices()
    del prices["MA"]

    with pytest.raises(ValueError, match="Missing data for MA"):
        align_prices(prices)


def test_not_enough_common_dates():
    prices = sample_prices()
    prices["MA"] = make_prices(["2026-01-05"], [500.0])

    with pytest.raises(ValueError, match="Not enough common dates"):
        align_prices(prices)


def test_negative_price():
    prices = sample_prices()
    prices["V"].loc["2026-01-05", "close"] = -1.0

    with pytest.raises(ValueError, match="strictly positive"):
        align_prices(prices)


def test_load_aligned_prices_offline(monkeypatch):
    monkeypatch.setattr("analytics.alignment.fetch_all_prices", sample_prices)

    result = load_aligned_prices()

    assert len(result) == 3
    assert result.columns.tolist() == ["V", "MA", "SP500"]
