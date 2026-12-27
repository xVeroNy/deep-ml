import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    grad = 1

    for func in reversed(functions):
        if func == "square":
            grad *= 2 * x
            x = x ** 2
        elif func == "sin":
            grad *= np.cos(x)
            x = np.sin(x)
        elif func == "exp":
            grad *= np.exp(x)
            x = np.exp(x)
        elif func == "log":
            grad *= 1 / x
            x = np.log(x)
    
    return grad