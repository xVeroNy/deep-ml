def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    denominator = len(samples)
    d = dict()
    for x in samples:
        if x not in d:
            d[x] = 1
        else:
            d[x] += 1
    d_new = []
    for key, value in sorted(d.items()):
        d_new.append((key, value / denominator))

    return d_new