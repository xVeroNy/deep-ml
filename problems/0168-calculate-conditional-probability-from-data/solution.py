def conditional_probability(data, x, y):
    """
    Returns the probability P(Y=y|X=x) from list of (X, Y) pairs.
    Args:
      data: List of (X, Y) tuples
      x: value of X to condition on
      y: value of Y to check
    Returns:
      float: conditional probability, rounded to 4 decimal places
    """
    # Your code here
    nominator, denominator = 0, 0
    for i, j in data:
      nominator += 1 if (i == x and j == y) else 0
      denominator += 1 if i == x else 0
    if denominator == 0: return 0
    return  nominator / denominator
    pass