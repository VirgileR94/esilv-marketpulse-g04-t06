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


def daily_returns(prices):
    """Daily returns in decimal form: P(t) / P(t-1) - 1."""
    returns = prices / prices.shift(1) - 1
    return returns.dropna()


def cumulative_performance(prices):
    """Cumulative performance in decimal form: P(t) / P(0) - 1."""
    return prices / prices.iloc[0] - 1


def base_100(prices):
    """Prices rebased to 100 on the first date: 100 * P(t) / P(0)."""
    return 100 * prices / prices.iloc[0]


def total_performance(prices):
    """Performance over the whole period in decimal form, one value per column."""
    return prices.iloc[-1] / prices.iloc[0] - 1


def relative_performance(prices, benchmark=BENCHMARK):
    """Performance of each stock minus the benchmark, in percentage points."""
    performance = total_performance(prices)
    stocks = performance.drop(benchmark)
    return 100 * (stocks - performance[benchmark])
