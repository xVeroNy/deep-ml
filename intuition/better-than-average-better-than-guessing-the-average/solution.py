import numpy as np

def fit_score(actual, predicted):
    # actual, predicted: one number per day
    # return 1 for perfect, 0 for no better than always guessing the average
    actual, predicted = np.array(actual), np.array(predicted)
    average = np.sum(actual) / len(actual)
    model = np.sum((actual - predicted) ** 2)
    lazy = np.sum((actual - average) ** 2)
    result = 1 - (model / lazy)
    return result
