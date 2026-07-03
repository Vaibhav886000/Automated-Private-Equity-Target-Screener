import yfinance as yf
import pandas as pd

def fetch_data(tickers, start_date, end_date):
    """
    Fetches adjusted close prices for a list of tickers.
    """
    df = yf.download(tickers, start=start_date, end=end_date)
    
    # Newer versions of yfinance sometimes drop 'Adj Close' or change the multi-index.
    if 'Adj Close' in df.columns.levels[0] if isinstance(df.columns, pd.MultiIndex) else 'Adj Close' in df.columns:
        data = df['Adj Close']
    else:
        data = df['Close']
        
    # Handle multi-index if only one ticker is requested vs multiple
    if isinstance(data, pd.Series):
        data = data.to_frame()
        
    # Drop columns (tickers) that completely failed to download
    data = data.dropna(axis=1, how='all')
    
    # Forward fill missing daily data, then drop remaining rows with NAs
    data = data.fillna(method='ffill').dropna()
    return data
