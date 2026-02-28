import math

def distance_euclidienne(x1: float, y1: float, x2: float, y2: float) -> float:
    """
    Calcule la distance euclidienne entre deux points 2D.
    """
    return round(math.sqrt((x2 - x1)**2 + (y2 - y1)**2), 2)
