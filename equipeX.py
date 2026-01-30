import numpy as np
import matplotlib.pyplot as plt
from suiteSn import suiteSn

X = 2#num équipe 
a = np.full((6, 1), 1.0)
b = np.arange(1, 7)
c = a.reshape(1, 6)
d = X * c

I = np.identify(6)
J = np.full((6, 6), 1.0)
K = np.diag(b)
L = 55 * I - J + 2 * (a @ c)
M = K.copy()
M[:, 0] = a. reshape(6,)
dd = np.linalg.det(M)
x = np.linalg.solve(M, M.T)
