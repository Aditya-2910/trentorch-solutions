import numpy as np
from numpy.typing import ArrayLike


def solve(a: ArrayLike, b: ArrayLike) -> float:
    """
    Compute the cosine of the angle between two equal-length vectors.

    Returns:
        A float in [-1, 1]. If either vector is all zeros the angle is undefined and the
        function returns `0.0`.
    """
    norm = lambda x: sum(i * i for i in x) ** 0.5
    asqs,bsqs = norm(a),norm(b)
    if asqs==0 or bsqs==0:
        return 0.0
    else:
        return np.dot(a,b)/(asqs*bsqs)
    
    pass
