#import all needed libraries
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

#Define list with names of the stocks needed:
#Apple, Microsoft, Nvidia, Jp Morgan, Goldman Sachs, Exxon Mobile, United Health, SPDR Gold, S&P 500
ticker_symbols = ["AAPL", "MSFT", "NVDA", "JPM", "GS", "XOM", "UNH", "GLD", "SPY"]

#download the data from yahoofinance, using the ticker symbols list, the starting date and end date.
raw_data = yf.download(ticker_symbols,start="2021-01-01",end="2026-12-01")
prices = raw_data['Close']
returns = prices.pct_change().dropna()

#calculate the annual mean and covariance
annual_expected = returns.mean() * 252
annual_covariance = returns.cov() * 252

#creating a portfolio splitting money equal across 9 stocks
weight = np.array([1/9] * 9)
def neg_sharpe(weights):
    port_return = np.sum(weights * annual_expected)
    port_volatility = np.sqrt(weights.T @ annual_covariance @ weights)
    return -(port_return - 0.04) / port_volatility


portfolio_return = np.sum(weight * annual_expected)
portfolio_volatility = np.sqrt(weight.T @ annual_covariance @ weight)

print(returns.head())
print(returns.shape)
print(f"Equal-Weight Return: {portfolio_return:.2%}")
print(f"Equal-Weight Volatility: {portfolio_volatility:.2%}")

sim_returns = []
sim_volatilities =[]
sim_sharpes = []

for i in range(10000):
    random_weights = np.random.random(9)
    random_weights = random_weights / np.sum(random_weights)

    port_return = np.sum(random_weights * annual_expected)
    sim_returns.append(port_return)

    port_volatility = np.sqrt(random_weights.T @ annual_covariance @ random_weights)
    sim_volatilities.append(port_volatility)

    port_sharpe = (port_return - 0.04) / port_volatility
    sim_sharpes.append(port_sharpe)

print(len(sim_returns))
constraints = {'type': 'eq', 'fun': lambda w: np.sum(w) - 1}
bounds = tuple((0, 1) for _ in range(9))
opt_result = minimize(neg_sharpe, weight, method='SLSQP', bounds=bounds, constraints=constraints)
opt_weights = opt_result.x

for ticker, w in zip(returns.columns,opt_weights):
    print(ticker)
    print(f"{w:.2%}")

opt_return = np.sum(opt_weights * annual_expected)
opt_volatility = np.sqrt(opt_weights.T @ annual_covariance@ opt_weights)

plt.scatter(sim_volatilities,sim_returns,c=sim_sharpes,cmap='viridis',alpha=0.5)
plt.scatter(opt_volatility, opt_return, color='red', marker='*', s=300, label='Max Sharpe Portfolio')
plt.legend()
plt.colorbar(label='Sharpe Ratio')
plt.xlabel('Annualized Volatility')
plt.ylabel('Annualized Return')
plt.title('Markowitz Efficient Frontier (10,000 Simulated Portfolios)')
plt.show()


train_returns = returns.loc['2021-01-01':'2024-12-31']
test_returns = returns.loc['2025-01-01': '2026-12-01']
train_expected = train_returns.mean() * 252
train_cov = train_returns.cov() * 252

def train_neg_sharpe(weights):
    port_return = np.sum(weights * train_expected)
    port_volatility = np.sqrt(weights.T @ train_cov @ weights)
    return -(port_return - 0.04) / port_volatility

opt_result = minimize(train_neg_sharpe, weight, method='SLSQP',bounds=bounds, constraints=constraints)
train_opt_weights = opt_result.x
test_opt_daily = test_returns @ train_opt_weights
test_eq_daily = test_returns @ weight
test_spy_daily = test_returns['SPY']
opt_growth = (1 + test_opt_daily).cumprod() * 10000
eq_growth  = (1 + test_eq_daily).cumprod() * 10000
spy_growth =  (1 + test_spy_daily).cumprod() * 10000

plt.figure(figsize=(10,6))
plt.plot(opt_growth, label='Max Sharpe Portfolio')
plt.plot(eq_growth, label='Equal-Weight Portfolio')
plt.plot(spy_growth, label='S&P 500 (SPY)')
plt.title('Out-of-Sample Backtest: $10,000 Growth (2025–2026)')
plt.ylabel('Portfolio Value ($)')
plt.legend()
plt.grid(True)
plt.show()

print(f"{opt_growth.iloc[-1]:,.2f}")
print(f"{eq_growth.iloc[-1]:,.2f}")
print(f"{spy_growth.iloc[-1]:,.2f}")