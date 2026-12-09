import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A=np.asarray(A)
    N,M=A.shape
    T=np.zeros((M,N))
    for i in range(M):
        for j in range(N):
            T[i,j]=A[j,i]
    return T
