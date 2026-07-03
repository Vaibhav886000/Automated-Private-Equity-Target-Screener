import numpy as np
import pandas as pd

def zscore(series):
    return (series - series.mean()) / np.std(series)

def backtest_pair(asset1, asset2, data, entry_z=2.0, exit_z=0.0):
    """
    Simulates a mean-reversion strategy on a cointegrated pair.
    We long the spread when z-score < -entry_z and short it when > entry_z.
    We exit positions when the z-score crosses exit_z.
    """
    df = pd.DataFrame(index=data.index)
    df['Asset1'] = data[asset1]
    df['Asset2'] = data[asset2]
    
    # Calculate price ratio and z-score of the ratio
    df['Ratio'] = df['Asset1'] / df['Asset2']
    # Use a rolling window (e.g., 60 days) to calculate moving z-score
    df['Z_Score'] = (df['Ratio'] - df['Ratio'].rolling(window=60).mean()) / df['Ratio'].rolling(window=60).std()
    
    # Generate Trading Signals
    df['Position_Asset1'] = 0
    df['Position_Asset2'] = 0
    
    # We enter a trade when Z-Score goes above/below the threshold
    # Short Asset1, Long Asset2 when Z > entry_z
    df.loc[df['Z_Score'] > entry_z, 'Position_Asset1'] = -1
    df.loc[df['Z_Score'] > entry_z, 'Position_Asset2'] = 1
    
    # Long Asset1, Short Asset2 when Z < -entry_z
    df.loc[df['Z_Score'] < -entry_z, 'Position_Asset1'] = 1
    df.loc[df['Z_Score'] < -entry_z, 'Position_Asset2'] = -1
    
    # Forward fill positions, then clear them if exit threshold is crossed
    df['Position_Asset1'] = df['Position_Asset1'].replace(0, np.nan).fillna(method='ffill')
    df['Position_Asset2'] = df['Position_Asset2'].replace(0, np.nan).fillna(method='ffill')
    
    # Exit condition: Z-Score crosses 0
    exit_mask = (df['Z_Score'] * df['Z_Score'].shift(1) < 0) | (abs(df['Z_Score']) < exit_z)
    df.loc[exit_mask, 'Position_Asset1'] = 0
    df.loc[exit_mask, 'Position_Asset2'] = 0
    
    df['Position_Asset1'] = df['Position_Asset1'].fillna(0)
    df['Position_Asset2'] = df['Position_Asset2'].fillna(0)
    
    # Calculate daily returns of the underlying assets
    df['Asset1_Returns'] = df['Asset1'].pct_change()
    df['Asset2_Returns'] = df['Asset2'].pct_change()
    
    # Calculate strategy daily returns (shifting positions by 1 to avoid lookahead bias)
    df['Strategy_Returns'] = (df['Position_Asset1'].shift(1) * df['Asset1_Returns']) + \
                             (df['Position_Asset2'].shift(1) * df['Asset2_Returns'])
                             
    # Calculate Cumulative Returns
    df['Cumulative_Returns'] = (1 + df['Strategy_Returns']).cumprod()
    
    # Calculate Sharpe Ratio (Assuming 252 trading days, 0% risk-free rate for simplicity)
    daily_mean = df['Strategy_Returns'].mean()
    daily_std = df['Strategy_Returns'].std()
    sharpe_ratio = (daily_mean / daily_std) * np.sqrt(252) if daily_std > 0 else 0
    
    return df, sharpe_ratio
