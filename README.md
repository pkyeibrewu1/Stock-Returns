# Mean-Variance Portfolio Optimizer & Out-of-Sample Backtester

A quantitative portfolio optimization and backtesting engine built in Python to construct the **Markowitz Efficient Frontier**, solve for maximum risk-adjusted asset allocations using constrained quadratic optimization, and evaluate out-of-sample performance against benchmark strategies.

---

## Overview
Modern Portfolio Theory demonstrates that combining assets with low or negative covariance reduces overall portfolio volatility without sacrificing expected return. This project ingests multi-year historical market data across nine cross-sector equities, commodities, and index ETFs (`AAPL`, `MSFT`, `NVDA`, `JPM`, `GS`, `XOM`, `UNH`, `GLD`, `SPY`) to:

1. **Model Risk & Return Relationships:** Compute annualized expected return vectors (\(\mathbf{\mu}\)) and the 9 × 9 annualized covariance matrix (\(\mathbf{\Sigma}\)) from daily percentage returns.
2. **Simulate the Efficient Frontier:** Run a **10,000-portfolio Monte Carlo simulation** of normalized long-only weight vectors to visualize the risk-return tradeoff and Sharpe ratio distribution.
3. **Solve for Optimal Allocations:** Use Sequential Least Squares Programming (`scipy.optimize.minimize` with `SLSQP`) to identify the exact **Maximum Sharpe Ratio Portfolio** under full-investment (\(\sum w_i = 1\)) and no-short-selling (\(0 \le w_i \le 1\)) constraints.
4. **Validate Out-of-Sample (2025–2026):** Eliminate look-ahead bias by training optimal weights exclusively on **2021–2024** historical data and backtesting cumulative growth of a **$10,000** investment across **2025–2026** against an **Equal-Weight** baseline and the **S&P 500 (`SPY`)**.

---

## Mathematical Framework

- **Annualized Portfolio Return:**  
  \(E(R_p) = \mathbf{w}^T\mathbf{\mu}\)

- **Annualized Portfolio Volatility:**  
  \(\sigma_p = \sqrt{\mathbf{w}^T\mathbf{\Sigma}\mathbf{w}}\)

- **Sharpe Ratio (assuming \(R_f = 4.0\%\)):**  
  \(\text{Sharpe} = \frac{E(R_p)-R_f}{\sigma_p}\)

---

## Visualizations

### Markowitz Efficient Frontier (10,000 Simulated Portfolios)

![Markowitz Efficient Frontier](https://github.com/pkyeibrewu1/Stock-Returns/blob/main/efficient-frontier.png)

### Out-of-Sample Backtest: $10,000 Growth (2025–2026)

![Out-of-Sample Backtest](https://github.com/pkyeibrewu1/Stock-Returns/blob/main/backtest-result.png)

---

## Tech Stack

- **Data Ingestion & Manipulation:** `yfinance`, `pandas`, `numpy`
- **Numerical Optimization:** `scipy.optimize` (`SLSQP`)
- **Visualization:** `matplotlib`

---

## How to Run

1. **Clone the repository:**

```bash
git clone https://github.com/pkyeibrewul/portfolio-optimizer.git
cd portfolio-optimizer
```

2. **Install dependencies:**

```bash
pip install yfinance pandas numpy scipy matplotlib
```

3. **Run the optimizer and backtester:**

```bash
python Stock-Returns/portfolio-optimizer.py
```
