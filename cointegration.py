import pandas as pd
import statsmodels.tsa.stattools as ts

def find_cointegrated_pairs(dataframe):
    """
    Finds cointegrated pairs from a dataframe of asset prices.
    Returns a list of tuples containing the stock pair, p-value, and test statistic.
    """
    print("Running Engle-Granger Cointegration tests...")
    n = dataframe.shape[1]
    keys = dataframe.keys()
    pairs = []
    
    # Iterate through all combinations
    for i in range(n):
        for j in range(i+1, n):
            asset_1 = dataframe[keys[i]]
            asset_2 = dataframe[keys[j]]
            
            # The null hypothesis is that there is no cointegration.
            # A low p-value (< 0.05) rejects the null hypothesis.
            score, pvalue, _ = ts.coint(asset_1, asset_2)
            
            if pvalue < 0.05:
                pairs.append((keys[i], keys[j], pvalue, score))
                
    # Sort pairs by lowest p-value (most statistically significant)
    pairs.sort(key=lambda x: x[2])
    return pairs
