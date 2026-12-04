def dot_product(x: list, y: list) -> float:
    """Return the dot product as a float; reject vectors of unequal length."""
    if len(x) != len(y):
        raise ValueError("dot product vectors must have the same length")

    total = 0
    for left, right in zip(x, y):
        total += left * right
    return float(total)
