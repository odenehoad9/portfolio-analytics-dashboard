import streamlit as st
from utils import (
    load_portfolio, fetch_price_history, calculate_daily_returns,
    calculate_portfolio_returns, get_sectors, sector_allocation
)
from analytics.risk import (
    annualised_return, annualised_volatility, sharpe_ratio, max_drawdown,
    calculate_beta, correlation_matrix, value_at_risk, rolling_volatility
)

st.set_page_config(page_title="Portfolio Analytics Dashboard", layout="wide")
st.title("📊 Portfolio Analytics Dashboard")

portfolio = load_portfolio("data/portfolio.csv")
tickers = portfolio["ticker"].tolist()

with st.spinner("Fetching market data..."):
    prices = fetch_price_history(tickers)
    daily_returns = calculate_daily_returns(prices)
    portfolio_returns, weights = calculate_portfolio_returns(daily_returns, prices, portfolio)

    benchmark_prices = fetch_price_history(["^GSPC"])
    benchmark_returns = calculate_daily_returns(benchmark_prices)
    beta = calculate_beta(portfolio_returns, benchmark_returns.iloc[:, 0])

st.header("Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Annualised Return", f"{annualised_return(portfolio_returns):.2%}")
col2.metric("Annualised Volatility", f"{annualised_volatility(portfolio_returns):.2%}")
col3.metric("Sharpe Ratio", f"{sharpe_ratio(portfolio_returns):.2f}")
col4.metric("Max Drawdown", f"{max_drawdown(portfolio_returns):.2%}")

col5, col6 = st.columns(2)
col5.metric("Beta (vs S&P 500)", f"{beta:.2f}")
col6.metric("Value at Risk (95%, 1-day)", f"{value_at_risk(portfolio_returns):.2%}")

st.header("Holdings")
st.dataframe(portfolio)

st.header("Portfolio Weights")
st.bar_chart(weights)

st.header("Sector Allocation")
with st.spinner("Fetching sector data..."):
    sectors = get_sectors(tickers)
    sector_weights = sector_allocation(portfolio, prices, sectors)
st.bar_chart(sector_weights)
st.dataframe(sector_weights.rename("Weight").apply(lambda x: f"{x:.1%}"))

st.header("Correlation Matrix")
st.dataframe(correlation_matrix(daily_returns))

st.header("Portfolio Value Over Time")
cumulative_returns = (1 + portfolio_returns).cumprod()
st.line_chart(cumulative_returns)

st.header("Rolling Volatility (30-Day, Annualised)")
rolling_vol = rolling_volatility(portfolio_returns)
st.line_chart(rolling_vol)
