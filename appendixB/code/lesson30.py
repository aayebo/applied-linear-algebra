import numpy as np
X = np.array([[1., 2.], [2., 4.], [3., 5.]])
C = np.cov(X, rowvar=False)
s, V = np.linalg.eigh(C)
print(s)
print(np.allclose(V @ np.diag(s) @ V.T, C))
print(np.allclose(V.T @ V, np.eye(2)))
