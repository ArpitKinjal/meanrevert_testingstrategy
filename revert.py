import numpy as np
import pandas as pd
import yfinance as yf
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller

def calculate_hurst(ts):
    lags = range(2, 100)
    tau = [np.sqrt(np.std(np.subtract(ts[lag:], ts[:-lag]))) for lag in lags]
    poly = np.polyfit(np.log(lags), np.log(tau), 1)
    return poly[0]

# 1. Download Data - Using February 2026 as the current context
tickers = ['PEP', 'KO']
# auto_adjust=True makes 'Close' the adjusted price
df = yf.download(tickers, start='2024-01-01', end='2026-02-20', auto_adjust=True)

# Selection: select the 'Close' column level and drop missing values
data = np.log(df['Close']).dropna()

# 2. Construct Spread (OLS)
# Regress Stock A (PEP) on Stock B (KO)
y = data[tickers[0]]  # Dependent Variable (PEP)
x = data[tickers[1]]  # Independent Variable (KO)
x_with_const = sm.add_constant(x)

model = sm.OLS(y, x_with_const).fit()

# Extract parameters using their string names to avoid KeyError: 1
beta = model.params[tickers[1]]
alpha = model.params['const']
spread = y - (beta * x + alpha)

# 3. ADF Test
adf_result = adfuller(spread)

# 4. Hurst Exponent
hurst = calculate_hurst(spread.values)

# 5. Half-Life
spread_lag = spread.shift(1)
spread_diff = spread.diff()
df_ou = pd.DataFrame({'diff': spread_diff, 'lag': spread_lag}).dropna()

# Regression for OU process
ou_model = sm.OLS(df_ou['diff'], sm.add_constant(df_ou['lag'])).fit()
lambda_val = ou_model.params['lag']
# Avoid division by zero
half_life = -np.log(2) / lambda_val if lambda_val < 0 else np.inf

# --- Results ---
print(f"\n--- Analysis for {tickers[0]} vs {tickers[1]} ---")
print(f"Hedge Ratio (Beta): {beta:.4f}")
print(f"ADF P-Value:        {adf_result[1]:.4f} {'(Stationary)' if adf_result[1] < 0.05 else '(Non-Stationary)'}")
print(f"Hurst Exponent:     {hurst:.4f} {'(Mean Reverting)' if hurst < 0.5 else '(Trending)'}")
print(f"Half-Life:          {half_life:.2f} days")
