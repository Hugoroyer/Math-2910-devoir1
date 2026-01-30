import numpy as np
from math import e

def suiteSn(n):
    S = np.array([e - 1.0])
    
    for k in range(1, n + 1):
        Sn = e - k * S[k - 1]
        S = np.append(S, Sn)
    return S