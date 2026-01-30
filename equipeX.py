import numpy as np
import matplotlib.pyplot as plt
from suiteSn import suiteSn

n = 10
valeurs = suiteSn(n)

plt.plot(valeurs)
plt.show()