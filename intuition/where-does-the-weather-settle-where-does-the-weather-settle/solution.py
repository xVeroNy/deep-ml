import numpy as np

def long_run_shares(tomorrow):
    # tomorrow: tomorrow[i][j] is the chance tomorrow is weather j when today is weather i (a numpy array, each row adds up to 1)
    # return the long-run share of days in each weather, in the table's order, adding up to 1, e.g. [0.6, 0.4]
    n = len(tomorrow)
    p = np.full(n, 0.5/n * 2)

    for day in range(1000):
        p_new = np.zeros(n)
        for j in range(n):
            for i in range(n):
                p_new[j] += p[i] * tomorrow[i][j]
        p = p_new
    return p
