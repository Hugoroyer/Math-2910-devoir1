import numpy as np
import matplotlib.pyplot as plt
from suiteSn import suiteSn

X = 250
a = np.full((6, 1), 1.0)
b = np.arange(1, 7)
c = a.reshape(1, 6)
d = X * c

I = np.identity(6)
J = np.full((6, 6), 1.0)
K = np.diag(b)
L = 55 * I - J + 2 * (a @ c)
M = K.copy()
M[:, 0] = a. reshape(6,)
dd = np.linalg.det(M)
x = np.linalg.solve(M, a)
N = np.linalg.solve(M, M.T)

print("a =\n", a)
print("b =\n", b)
print("c =\n", c)
print("d =\n", d)
print("I =\n", I)
print("J =\n", J)
print("K =\n", K)
print("L =\n", L)
print("M =\n", M)
print("dd =\n", dd)
print("x =\n", x)
print("N =\n", N)

plt.figure()
plt.matshow(N)
plt.title("Matrice N")
plt.colorbar()

def f(x):
    return -(x**2)/2 + np.exp(x) + np.sin(x)

x_plot = np.linspace(0, 1, 101)
plt.figure()
plt.plot(x_plot, f(x_plot))
plt.title("Figure 2 : Graphe de f sur [0,1]")
plt.xlabel("x")
plt.ylabel("f(x)")

S = suiteSn(19)
n_vals = np.arange(0, 20)

plt.figure()
plt.plot(n_vals, S, marker="o")
plt.title("Figure 3 : Valeurs de S_n pour n=0..19")
plt.xlabel("n")
plt.ylabel("S_n")

fp0 = 2.0

h_vals = np.array([10.0**(-k) for k in range(1, 13)])  # 1e-1 ... 1e-12
erreurs = np.array([abs(fp0 - (f(h) - f(0.0))/h) for h in h_vals])

plt.figure()
plt.loglog(h_vals, erreurs, marker="o")
plt.title("Figure 4 : Erreur |f'(0) - D(0,h)| en fonction de h")
plt.xlabel("h")
plt.ylabel("Erreur")

plt.show()