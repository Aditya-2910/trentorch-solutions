import numpy as np
from numpy.typing import ArrayLike


def solve(A: ArrayLike, x: ArrayLike) -> np.ndarray:
    """
    Multiply an m x n matrix by a length-n vector by computing each output entry as the dot
    product of one matrix row with the vector.

    Returns:
        A NumPy array of length m.
    """
    A,x = np.asarray(A),np.asarray(x)
    return np.matmul(A,x.T).T

    
    pass
