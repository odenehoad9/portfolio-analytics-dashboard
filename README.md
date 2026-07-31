# Portfolio Analytics Dashboard

An interactive Python dashboard for analysing investment portfolio performance and risk, built with real historical market data.

## Overview

This tool takes a set of portfolio holdings (ticker, shares, cost basis) and calculates institutional-style risk and performance metrics — the kind used in professional portfolio management — then visualises them in an interactive dashboard.

![Dashboard Screenshot](screenshot.png)

## Features

- **Live market data** — historical prices pulled directly from Yahoo Finance via `yfinance`
- **Portfolio-level returns** — weighted by actual position value, not just share count
- **Sector allocation breakdown** — portfolio weight by GICS sector, revealing concentration risk beyond stock-level correlation
- **Risk metrics:**
  - Annualised return & volatility
  - Sharpe ratio
  - Maximum drawdown
  - Beta (vs S&P 500)
  - Correlation matrix across holdings
  - Value at Risk (VaR, 95% confidence, historical method)
  - Rolling volatility (30-day, annualised) — visualises how risk changes over time
  - **Sector allocation breakdown** — portfolio weight by GICS sector, revealing concentration risk beyond stock-level correlation
- **Interactive dashboard** built with Streamlit

## Sample Insight

Analysing a 5-stock portfolio weighted toward AI/tech names (NVDA, MSFT, GOOGL, AAPL) alongside JPM reveals two layers of diversification that tell different stories:

- **Stock-level correlation** is moderate across the board (no pair above 0.46), suggesting reasonable diversification
- **Sector-level allocation** tells a different story: the portfolio is 47.2% concentrated in Technology alone, with Financial Services (33.6%) carried entirely by a single holding (JPM) and Communication Services (19.2%) by another (GOOGL)

This highlights a common risk-management blind spot: pairwise stock correlation and sector concentration are separate risk dimensions — a portfolio can look diversified by one measure while carrying significant concentration risk by the other.

## Tech Stack

- Python
- pandas, numpy
- yfinance
- Streamlit
- (matplotlib/plotly if you add charts beyond Streamlit's built-ins)

## Running Locally

```bash
git clone https://github.com/odenehoad9/portfolio-analytics-dashboard.git
cd portfolio-analytics-dashboard
python -m venv venv
venv\Scripts\activate   # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
streamlit run dashboard.py
```

## Project Structure
portfolio-dashboard/
├── analytics/
│   └── risk.py          # Risk metric calculations
├── data/
│   └── portfolio.csv    # Sample portfolio holdings
├── utils.py              # Data loading & returns calculations
├── app.py                 # Script version (terminal output)
├── dashboard.py           # Streamlit dashboard
└── requirements.txt

## Possible Extensions

- Rolling volatility over time
- Sector/geographic diversification breakdown
- Portfolio optimisation (efficient frontier)
