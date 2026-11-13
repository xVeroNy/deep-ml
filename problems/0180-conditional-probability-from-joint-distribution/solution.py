def conditional_probability(joint_distribution: dict) -> float:
    """
    Compute conditional probability P(A|B) from a joint probability distribution.

    Args:
        joint_distribution (dict): dictionary with keys ('A','B'), ('A','`B'), ('`A','B'), ('`A','`B')

    Returns:
        float: Conditional probability P(A|B)
    """
    # Your code here
    nominator, denominator = 0, 0
    for key, value in joint_distribution.items():
        # print(key, value)
        if key[1] == "B":
            denominator += value
            if key[0] == "A": 
                nominator += value
    return 0 if denominator == 0 else round(nominator / denominator, 4)

