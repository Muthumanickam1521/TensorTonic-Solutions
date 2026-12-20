import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    #A = np.array(A)
    tmp = []
    for i in range(len(A)):
        tmp.append(A[i])
    tmp = np.stack((tmp), axis=1)
    return tmp