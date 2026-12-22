import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    """
    Return the unit vector that points in the same direction as a non-zero vector.

    Returns:
        A NumPy array of the same shape with length 1. A zero vector has no direction, so it
        raises `ValueError`.
    """
    s = sum([ele*ele for ele in x])**(0.5)
    if s==0:
        raise ValueError
    else:
        return np.asarray(x)/s
    pass
