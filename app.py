import pandas as pd
import yfinance as yf

from utils import load_portfolio, fetch_price_history, calculate_daily_returns, calculate_portfolio_returns
from analytics.risk import (
    annualised_return, annualised_volatility, sharpe_ratio, max_drawdown,
    calculate_beta, correlation_matrix, value_at_risk, rolling_volatility
)

if __name__ == "__main__":
    portfolio = load_portfolio("data/portfolio.csv")
    print("Portfolio holdings:")
    print(portfolio)

    tickers = portfolio["ticker"].tolist()
    prices = fetch_price_history(tickers)
    print(f"\nTotal days of price data: {len(prices)}")
    print("\nPrice history (last 5 rows):")
    print(prices.tail())

    daily_returns = calculate_daily_returns(prices)
    print("\nDaily returns (last 5 rows):")
    print(daily_returns.tail())

    portfolio_returns, weights = calculate_portfolio_returns(daily_returns, prices, portfolio)

    rolling_vol = rolling_volatility(portfolio_returns)
    print("\nRolling Volatility (30-Day, Annualised) — last 5 rows:")
    print(rolling_vol.tail())

    benchmark_prices = fetch_price_history(["^GSPC"], start="2023-01-01")  # S&P 500
    benchmark_returns = calculate_daily_returns(benchmark_prices)
    
    beta = calculate_beta(portfolio_returns, benchmark_returns.iloc[:, 0])
    
    print("\nPortfolio weights by value:")
    print(weights)
    print(f"Beta (vs S&P 500): {beta:.2f}")
    print("\nPortfolio daily returns (last 5 rows):")
    print(portfolio_returns.tail())
    print("\n--- Risk Metrics ---")
    print(f"Annualised Return: {annualised_return(portfolio_returns):.2%}")
    print(f"Annualised Volatility: {annualised_volatility(portfolio_returns):.2%}")
    print(f"Sharpe Ratio: {sharpe_ratio(portfolio_returns):.2f}")
    print(f"Max Drawdown: {max_drawdown(portfolio_returns):.2%}")
    print("\n--- Correlation Matrix ---")
    print(correlation_matrix(daily_returns))
    print("\n--- Value at Risk (95% confidence, 1-day) ---")
    print(f"VaR: {value_at_risk(portfolio_returns):.2%}")