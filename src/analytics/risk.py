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
