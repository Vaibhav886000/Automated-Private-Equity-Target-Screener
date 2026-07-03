import matplotlib.pyplot as plt
import os

def plot_results(backtest_df, asset1, asset2, entry_z=2.0):
    """
    Generates professional charts to visualize the trading strategy.
    Saves the charts to the current directory.
    """
    print(f"Generating charts for {asset1} vs {asset2}...")
    
    # Plot 1: Z-Score and Trading Thresholds
    plt.figure(figsize=(12, 6))
    backtest_df['Z_Score'].plot()
    plt.axhline(entry_z, color='red', linestyle='--', label=f'Short Spread (Z > {entry_z})')
    plt.axhline(-entry_z, color='green', linestyle='--', label=f'Long Spread (Z < {-entry_z})')
    plt.axhline(0, color='black', linestyle='-', label='Mean (Exit)')
    plt.title(f'Rolling Z-Score for {asset1}/{asset2} Ratio')
    plt.legend()
    plt.grid(True)
    plt.savefig('zscore_plot.png')
    plt.close()
    
    # Plot 2: Cumulative Strategy Returns
    plt.figure(figsize=(12, 6))
    backtest_df['Cumulative_Returns'].plot(color='purple')
    plt.title(f'Cumulative Strategy Returns: {asset1} & {asset2} Pair Trade')
    plt.ylabel('Portfolio Value (Base 1.0)')
    plt.grid(True)
    plt.savefig('cumulative_returns.png')
    plt.close()
    
    print("Charts saved as 'zscore_plot.png' and 'cumulative_returns.png'.")
