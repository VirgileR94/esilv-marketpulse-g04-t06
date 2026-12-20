import pandas as pd
import pytest

from data.yahoo_provider import fetch_prices, normalize_prices


def test_normalize_prices():
    history = pd.DataFrame(
        {"Close": [100.0, 105.0, 110.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"]),
    )

    result = normalize_prices(history, "V")

    assert len(result) == 3
    assert result.columns.tolist() == ["close"]
    assert result.index[0] == "2026-01-05"
    assert result["close"].iloc[0] == 100.0


def test_missing_prices():
    history = pd.DataFrame(
        {"Close": [100.0, None, 110.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"]),
    )

    result = normalize_prices(history, "MA")

    assert len(result) == 2
    assert result["close"].tolist() == [100.0, 110.0]


def test_empty_data():
    history = pd.DataFrame()

    with pytest.raises(ValueError, match="No data available"):
        normalize_prices(history, "V")


def test_missing_close_column():
    history = pd.DataFrame(
        {"Open": [100.0, 105.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06"]),
    )

    with pytest.raises(ValueError, match="Missing closing prices"):
        normalize_prices(history, "SP500")


def test_not_enough_prices():
    history = pd.DataFrame(
        {"Close": [100.0]},
        index=pd.to_datetime(["2026-01-05"]),
    )

    with pytest.raises(ValueError, match="Not enough valid prices"):
        normalize_prices(history, "V")


def test_unknown_ticker():
    with pytest.raises(ValueError, match="Unknown ticker"):
        fetch_prices("INVALID")
