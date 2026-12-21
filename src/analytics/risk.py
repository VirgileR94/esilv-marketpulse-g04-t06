import numpy as np

from analytics.performance import daily_returns

TRADING_DAYS = 252


def annualized_volatility(prices):
    """Annualized volatility in decimal form, one value per column.

    Sample standard deviation of the daily returns times sqrt(252).
    """
    returns = daily_returns(prices)

    if len(returns) < 2:
        raise ValueError("At least three prices are needed for the volatility")

    return returns.std() * np.sqrt(TRADING_DAYS)


def drawdown(prices):
    """Drawdown in decimal form: P(t) / highest price reached until t - 1."""
    running_max = prices.cummax()
    return prices / running_max - 1


def max_drawdown(prices):
    """Maximum drawdown in decimal form (0 or negative), one value per column."""
    if len(prices) < 2:
        raise ValueError("At least two prices are needed for the drawdown")

    return drawdown(prices).min()
