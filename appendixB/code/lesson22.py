import numpy as np
from scipy.linalg import solve_triangular
t = np.arange(4.)
y = np.array([8., 6., 5., 3.])
X = np.column_stack((np.ones(4), t))
Q, R = np.linalg.qr(X)
b = solve_triangular(R, Q.T @ y)
e = y - X @ b
print(b, e @ e)
print(np.allclose(X.T @ e, 0))
