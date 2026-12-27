import numpy as np

def activation_derivatives(x: float) -> dict[str, float]:
    """
    Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.
    
    Args:
        x: Input value
        
    Returns:
        Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
    """
    s = 1 / (1 + np.exp(-x))
    s_d = s * (1 - s)
    return {
        "sigmoid": s_d,
        "tanh": 1 - np.tanh(x) ** 2,
        "relu": 1 if x > 0 else 0
    }