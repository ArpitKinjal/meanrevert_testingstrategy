How would you test statistically whether a spread between two stocks is mean-reverting?

>>Testing Whether a Spread Between Two Stocks is Mean-Reverting

To statistically test whether a spread between two stocks is mean-reverting, the following metrics are computed: Hedge Ratio (Beta), ADF P-Value, Hurst Exponent, and Half-Life of Mean Reversion.

Hedge Ratio (Beta)

The hedge ratio is estimated using Ordinary Least Squares (OLS) regression of one stock price series on the other.

Model:

P_A(t) = alpha + beta * P_B(t) + epsilon_t

The hedge ratio beta is the slope coefficient of this regression and represents the relative sensitivity between the two stocks.

It can also be computed using covariance:

beta = Cov(P_A, P_B) / Var(P_B)

The spread is then constructed as:

S_t = P_A(t) - beta * P_B(t)

This spread isolates relative mispricing and is the object of mean-reversion testing.

ADF P-Value

The Augmented Dickey–Fuller (ADF) test is applied to the spread series S_t to test for stationarity.

Model:

Delta S_t = gamma * S_(t-1) + sum(phi_i * Delta S_(t-i)) + epsilon_t

Hypotheses:

Null hypothesis: The spread has a unit root (non-stationary)

Alternative hypothesis: The spread is stationary

Interpretation:

If p-value < 0.05, reject the null hypothesis → spread is stationary → mean-reverting

If p-value >= 0.05, cannot reject non-stationarity → no evidence of mean reversion

Hurst Exponent

The Hurst exponent measures persistence or anti-persistence in a time series.

Relationship:

E[(X(t+tau) − X(t))^2] proportional to tau^(2H)

Interpretation:

H < 0.5 → anti-persistent behavior → mean-reverting

H = 0.5 → random walk

H > 0.5 → persistent trending behavior

Practical estimation:

Compute lagged differences for multiple lags

Compute standard deviation for each lag

Regress log(standard deviation) on log(lag)

The slope of the regression is the Hurst exponent

Half-Life of Mean Reversion

The half-life measures how quickly the spread reverts to its mean and is derived from an Ornstein–Uhlenbeck representation.

Regression:

Delta S_t = lambda * S_(t-1) + epsilon_t

Half-life formula:

Half-life = -ln(2) / lambda

where lambda < 0 indicates mean reversion.

Interpretation:

Short half-life → fast reversion → good trading candidate

Long half-life → slow reversion → weaker opportunity

Conclusion Template

The hedge ratio is estimated via OLS regression and used to construct the spread between the two stocks. Stationarity of the spread is evaluated using the Augmented Dickey–Fuller test, where a statistically significant p-value indicates mean reversion. The Hurst exponent provides additional evidence by measuring anti-persistence in the spread dynamics. Finally, the half-life of mean reversion quantifies the speed of adjustment toward the long-run mean, which is relevant for trading horizon selection. Together, these metrics provide a comprehensive statistical assessment of whether the spread is mean-reverting.
