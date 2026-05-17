import numpy as np


def calculate_covariance_matrix(
    returns
):

    covariance_matrix = (
        returns.cov() * 252
    )

    return covariance_matrix


def calculate_portfolio_volatility(
    returns,
    weights
):

    covariance_matrix = (
        calculate_covariance_matrix(
            returns
        )
    )

    volatility = np.sqrt(
        np.dot(
            weights.T,
            np.dot(
                covariance_matrix,
                weights
            )
        )
    )

    return volatility


def calculate_sharpe_ratio(
    portfolio_return,
    portfolio_volatility,
    risk_free_rate=0.02
):

    sharpe_ratio = (
        portfolio_return
        - risk_free_rate
    ) / portfolio_volatility

    return sharpe_ratio