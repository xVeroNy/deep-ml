import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here

    n = len(g_coeffs)
    gx = 0
    for i in range(n):
        gx += g_coeffs[i] * x ** (n - 1 - i)
    #return gx

    gp = 0
    for i in range(n-1):
        gp += (n - 1 - i) * g_coeffs[i] * x ** (n - 2 - i)

    m = len(h_coeffs)
    hx = 0
    for i in range(m):
        hx += h_coeffs[i] * x ** (m - 1 - i)

    hp = 0
    for i in range(m - 1):
        hp += (m - 1 - i) * h_coeffs[i] * x ** (m - 2 - i)

    return (gp * hx - gx * hp) / (hx ** 2)