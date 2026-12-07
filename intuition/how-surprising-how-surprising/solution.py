import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    return sum(0 if c == 0 else c * math.log2(1 / c) for c in chances)
