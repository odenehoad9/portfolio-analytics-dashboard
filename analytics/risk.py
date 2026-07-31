import numpy as np

def annualised_return(portfolio_returns, trading_days=252):
    """Compound daily returns to an annualised figure."""
    total_return = (1 + portfolio_returns).prod() - 1
    n_days = len(portfolio_returns)
    annualised = (1 + total_return) ** (trading_days / n_days) - 1
    return annualised

def annualised_volatility(portfolio_returns, trading_days=252):
    """Standard deviation of returns, scaled to a yearly figure."""
    return portfolio_returns.std() * np.sqrt(trading_days)

def sharpe_ratio(portfolio_returns, risk_free_rate=0.04, trading_days=252):
    """Risk-adjusted return: excess return per unit of volatility."""
    ann_return = annualised_return(portfolio_returns, trading_days)
    ann_vol = annualised_volatility(portfolio_returns, trading_days)
    return (ann_return - risk_free_rate) / ann_vol

def max_drawdown(portfolio_returns):
    """Largest peak-to-trough decline in portfolio value."""
    cumulative = (1 + portfolio_returns).cumprod()
    running_max = cumulative.cummax()
    drawdown = (cumulative - running_max) / running_max
    return drawdown.min()

def calculate_beta(portfolio_returns, benchmark_returns):
    """Portfolio's sensitivity to benchmark (market) movements."""
    aligned = portfolio_returns.align(benchmark_returns, join="inner")
    port_ret, bench_ret = aligned
    covariance = np.cov(port_ret, bench_ret)[0][1]
    benchmark_variance = np.var(bench_ret)
    return covariance / benchmark_variance

def correlation_matrix(daily_returns):
    """Correlation between each holding's daily returns."""
    return daily_returns.corr()

def value_at_risk(portfolio_returns, confidence=0.95):
    """Historical VaR: the loss threshold not expected to be exceeded 
    with the given confidence level, over one day."""
    return np.percentile(portfolio_returns, (1 - confidence) * 100)

def rolling_volatility(portfolio_returns, window=30, trading_days=252):
    """Annualised volatility over a rolling window (e.g. trailing 30 trading days)."""
    return portfolio_returns.rolling(window=window).std() * np.sqrt(trading_days)