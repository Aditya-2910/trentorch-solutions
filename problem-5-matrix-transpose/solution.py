import numpy as np
from numpy.typing import ArrayLike


def solve(A: ArrayLike) -> np.ndarray:
    """
    Return the transpose of a rectangular matrix, swapping its rows and columns.

    Returns:
        A NumPy array of shape (n, m) for an m x n input.
    """
    return np.asarray(A).T
    
    pass
