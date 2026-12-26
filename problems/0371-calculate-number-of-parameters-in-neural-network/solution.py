def calculate_parameters(layers: list[dict]) -> int:
    """
    Calculate the total number of trainable parameters in a neural network.

    Args:
        layers: List of dictionaries, each describing a layer.

    Returns:
        Total number of trainable parameters (int).
    """
    total = 0
    for l in layers:
        bias = l.get("bias", True)
        if l["type"] == "dense":
            total += l["output_size"] * (l["input_size"] + bias)
        elif l["type"] == "conv2d":
            total += l["out_channels"] * (l["in_channels"] * l["kernel_size"] ** 2 + bias)
    return total    