import numpy as np
from numpy.typing import ArrayLike


def solve(A: ArrayLike) -> float:
    """
    Compute the Frobenius norm of a matrix: the square root of the sum of the squares of all
    its entries.

    Returns:
        A float.
    """
    frobeniusnorm = lambda x: sum([x[i][j]*x[i][j] for i in range(x.shape[0]) for j in range(x.shape[1])])**(0.5)

    return frobeniusnorm(np.asarray(A))

    
    pass
