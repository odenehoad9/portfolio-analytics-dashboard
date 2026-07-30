import pandas as pd
import yfinance as yf

def load_portfolio(csv_path):
    """Load portfolio holdings from CSV."""
    portfolio = pd.read_csv(csv_path)
    return portfolio

def fetch_price_history(tickers, start="2023-01-01"):
    """Download historical adjusted close prices for a list of tickers."""
    data = yf.download(tickers, start=start)["Close"]
    return data

def calculate_daily_returns(prices):
    """Calculate daily percentage returns for each ticker."""
    returns = prices.pct_change().dropna()
    return returns

def calculate_portfolio_returns(daily_returns, prices, portfolio):
    """Calculate weighted daily portfolio returns based on position value."""
    portfolio = portfolio.set_index("ticker")
    latest_prices = prices.iloc[-1]
    
    position_values = portfolio["shares"] * latest_prices
    weights = position_values / position_values.sum()
    
    portfolio_returns = (daily_returns * weights).sum(axis=1)
    return portfolio_returns, weights