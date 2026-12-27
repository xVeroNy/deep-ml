def find_treasure(start_x: float) -> float:
    """
    Find the x-coordinate where f(x) = x^4 - 3x^3 + 2 is minimized.

  Returns:
        float: The x-coordinate of the minimum point.
    """
    x = start_x
    for _ in range(1000):
        if abs(x) < 0.1:
            x = 0.1
        else:
            gd = 4 * x ** 3 - 9 * x ** 2
            x = x - 0.01 * gd
    return x

    