import pandas as pd

PERIOD_MONTHS = {"1M": 1, "3M": 3, "6M": 6, "1Y": 12}
BENCHMARK = "SP500"


def select_period(prices, period):
    """Keep only the prices of the selected period (1M, 3M, 6M or 1Y).

    The period ends on the last available date. All indicators must be
    calculated again on the returned data, starting from its first date.
    """
    if period not in PERIOD_MONTHS:
        raise ValueError(f"Unknown period: {period}")

    end_date = prices.index.max()
    start_date = end_date - pd.DateOffset(months=PERIOD_MONTHS[period])
    selected = prices[prices.index >= start_date]

    if len(selected) < 2:
        raise ValueError(f"Not enough data for the period {period}")

    return selected
