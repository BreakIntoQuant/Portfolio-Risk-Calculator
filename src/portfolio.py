import numpy as np


def calculate_returns(data):

    returns = data.pct_change().dropna()

    return returns


def calculate_portfolio_return(
    returns,
    weights
):

    mean_returns = returns.mean() * 252

    portfolio_return = np.sum(
        mean_returns * weights
    )

    return portfolio_return