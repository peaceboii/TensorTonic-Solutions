import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a=np.asarray(a)
    b=np.asarray(b)
    n=np.dot(a,b)
    d=np.linalg.norm(a)
    d1=np.linalg.norm(b)
    if d==0 or d1==0:
        return 0.0
    r=n/(d*d1)
    return r
    