import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.array(A)
    matA_dim = A.shape
    matA_t = np.zeros((matA_dim[1], matA_dim[0]))

    tmp = []
    for i in range(matA_dim[0]):
        tmp.append(A[i][:])  
    return np.stack((tmp), axis=1)