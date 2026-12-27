import numpy as np

def backprop_chain(a0: float, y: float, w: list, b: list) -> dict:
    """
    Compute gradients of C = (a_L - y)^2 with respect to each weight and bias
    in a chain network where every layer has a single sigmoid neuron.

    Args:
        a0: input activation (scalar)
        y: target value (scalar)
        w: list of L weights
        b: list of L biases

    Returns:
        Dictionary with keys 'dW' and 'dB', each a list of L floats rounded to 6 places.
    """
    L = len(w)
    a = [a0]
    dW = [0.0] * L
    dB = [0.0] * L

    for l in range(L):
        z = w[l] * a[l] + b[l]
        a.append(1 / (1 + np.exp(-z)))

    grad = 2 * (a[-1] - y)
    for l in reversed(range(L)):
        sigma = a[l+1]
        sigma_d = sigma * (1 - sigma)
        delta = grad * sigma_d
        dW[l] = round(float(delta * a[l]), 6)
        dB[l] = round(float(delta), 6)
        grad = delta * w[l] 

    return {
        "dW": dW,
        "dB": dB,
    }