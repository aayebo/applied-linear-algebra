import numpy as np
from scipy.linalg import solve_triangular
S = np.array([[4.,2.],[2.,2.]])
L = np.linalg.cholesky(S)
W = solve_triangular(L,np.eye(2),lower=True)
print(W@S@W.T)
print(W@np.array([4,3]))
