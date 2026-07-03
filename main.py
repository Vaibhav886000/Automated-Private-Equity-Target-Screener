import warnings
from data_fetcher import fetch_data
from cointegration import find_cointegrated_pairs
from backtester import backtest_pair
from visualize import plot_results

# Suppress warnings for cleaner terminal output
warnings.filterwarnings('ignore')

def main():
    print("--- ALGORITHMIC PAIRS TRADING ENGINE ---")
    
    # Define parameters (Classic highly correlated pairs)
    tickers = ['V', 'MA', 'KO', 'PEP', 'CVX', 'XOM', 'HD', 'LOW'] 
    start_date = '2018-01-01'
    end_date = '2024-01-01'
    
    # Step 1: Fetch Data
    data = fetch_data(tickers, start_date, end_date)
    print(f"Successfully downloaded data for {len(tickers)} assets.\n")
    
    # Step 2: Find Cointegrated Pairs
    pairs = find_cointegrated_pairs(data)
    
    if not pairs:
        print("No cointegrated pairs found. Try different tickers or timeframe.")
        return
        
    print("\nTop 3 Cointegrated Pairs:")
    for i in range(min(3, len(pairs))):
        print(f"{i+1}. {pairs[i][0]} and {pairs[i][1]} (p-value: {pairs[i][2]:.4f})")
        
    # Step 3: Backtest the absolute best pair
    best_pair = pairs[0]
    asset1, asset2 = best_pair[0], best_pair[1]
    
    print(f"\nBacktesting Mean-Reversion Strategy on {asset1} and {asset2}...")
    backtest_df, sharpe_ratio = backtest_pair(asset1, asset2, data)
    
    final_return = (backtest_df['Cumulative_Returns'].iloc[-1] - 1) * 100
    
    print(f"--- BACKTEST RESULTS ({asset1}/{asset2}) ---")
    print(f"Total Cumulative Return: {final_return:.2f}%")
    print(f"Sharpe Ratio: {sharpe_ratio:.2f}")
    
    # Step 4: Visualize
    plot_results(backtest_df, asset1, asset2)

if __name__ == "__main__":
    main()
