import numpy as np

def jensen_shannon_divergence(P: list[float], Q: list[float]) -> float:
    """
    Compute the Jensen-Shannon Divergence between two probability distributions.
    
    Args:
        P: First probability distribution
        Q: Second probability distribution
    
    Returns:
        Jensen-Shannon Divergence value
    """
    # Your code here
    P, Q = np.array(P), np.array(Q)
    M = 0.5 * (P + Q)
    KL_PM = np.sum(P[P > 0] * np.log(P[P > 0] / M[P > 0]))
    KL_QM = np.sum(Q[Q > 0] * np.log(Q[Q > 0] / M[Q > 0]))
    return 0.5 * (KL_PM + KL_QM)