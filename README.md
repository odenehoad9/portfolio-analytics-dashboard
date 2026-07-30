# Portfolio Analytics Dashboard

An interactive Python dashboard for analysing investment portfolio performance and risk, built with real historical market data.

## Overview

This tool takes a set of portfolio holdings (ticker, shares, cost basis) and calculates institutional-style risk and performance metrics — the kind used in professional portfolio management — then visualises them in an interactive dashboard.

![Dashboard Screenshot](screenshot.png)

## Features

- **Live market data** — historical prices pulled directly from Yahoo Finance via `yfinance`
- **Portfolio-level returns** — weighted by actual position value, not just share count
- **Risk metrics:**
  - Annualised return & volatility
  - Sharpe ratio
  - Maximum drawdown
  - Beta (vs S&P 500)
  - Correlation matrix across holdings
  - Value at Risk (VaR, 95% confidence, historical method)
- **Interactive dashboard** built with Streamlit

## Sample Insight

Analysing a 5-stock portfolio weighted toward AI/tech names (NVDA, MSFT, GOOGL, AAPL) alongside JPM, the correlation matrix shows JPM has meaningfully lower correlation with every other holding (0.20–0.29) than the tech names have with each other (up to 0.46) — meaningful diversification, despite the portfolio looking concentrated in tech at first glance.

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
