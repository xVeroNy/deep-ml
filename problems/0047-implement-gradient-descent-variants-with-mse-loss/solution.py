import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    w = weights.copy()

    if method == "batch":
        batch_size = len(X)
    elif method == "stochastic":
        batch_size = 1

    for _ in range(n_epochs):
        for i in range(0, len(X), batch_size):
            X_b = X[i: i + batch_size]
            y_b = y[i: i + batch_size]
            k = len(X_b)
            g = 2 / k * X_b.T @ (X_b @ w - y_b)
            w = w - learning_rate * g

    return w
