import math

def penalty(chance: float) -> float:
    """Return log-loss penalty (0 = perfect forecast at chance 1.0)."""
    if chance <= 0:
        return math.inf
    if chance >= 1:
        return 0.0
    return -math.log(chance)
