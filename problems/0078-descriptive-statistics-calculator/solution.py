import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    mean = np.mean(data)
    median = np.median(data)
    variance = np.var(data)
    std = np.std(data)
    p25, p50, p75 = np.percentile(data, [25, 50, 75])
    iqr = p75 - p25
    values, counts = np.unique(data, return_counts=True)
    mode = values[np.argmax(counts)]
    return {'mean': mean, 'median': median, 'mode': mode, 'variance': variance, 'standard_deviation': std, '25th_percentile': p25, '50th_percentile': p50, '75th_percentile': p75, 'interquartile_range': iqr}