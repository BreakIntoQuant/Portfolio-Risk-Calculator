from data_loader import fetch_portfolio_data

from portfolio import (
    calculate_returns,
    calculate_portfolio_return
)

from risk_metrics import (
    calculate_covariance_matrix,
    calculate_portfolio_volatility,
    calculate_sharpe_ratio
)

from visualization import (
    plot_correlation_matrix
)

import numpy as np


def main():

    tickers = [
        "AAPL",
        "MSFT",
        "GOOGL",
        "AMZN"
    ]

    weights = np.array([
        0.25,
        0.25,
        0.25,
        0.25
    ])

    data = fetch_portfolio_data(
        tickers,
        "2020-01-01",
        "2025-01-01"
    )

    returns = calculate_returns(data)

    portfolio_return = (
        calculate_portfolio_return(
            returns,
            weights
        )
    )

    covariance_matrix = (
        calculate_covariance_matrix(
            returns
        )
    )

    portfolio_volatility = (
        calculate_portfolio_volatility(
            returns,
            weights
        )
    )

    sharpe_ratio = (
        calculate_sharpe_ratio(
            portfolio_return,
            portfolio_volatility
        )
    )

    print("\nPortfolio Return:")
    print(portfolio_return)

    print("\nPortfolio Volatility:")
    print(portfolio_volatility)

    print("\nSharpe Ratio:")
    print(sharpe_ratio)

    print("\nCovariance Matrix:")
    print(covariance_matrix)

    plot_correlation_matrix(returns)


if __name__ == "__main__":
    main()