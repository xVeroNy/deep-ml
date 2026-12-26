import numpy as np


def digit_network_forward(image, weights, biases):
    """Run an image through a fully connected sigmoid network.

    Returns (output activations rounded to 4 decimals, predicted digit).
    """
    a = np.asarray(image).flatten()

    for W, b in zip(weights, biases):
        W = np.asarray(W)
        b = np.asarray(b)
        z = W @ a + b
        a = 1 / (1 + np.exp(-z))

    return np.round(a, 4).tolist(), int(np.argmax(a)) 