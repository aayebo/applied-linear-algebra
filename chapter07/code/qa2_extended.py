import numpy as np
A = np.array([[1, 1], [1, 1.01], [1, 0.99]], dtype=float)
y = np.array([2, 2.01, 1.99], dtype=float)
x = np.linalg.lstsq(A, y, rcond=None)[0]
e = y - A @ x
s = np.linalg.svd(A, compute_uv=False)
yp = y.copy(); yp[-1] += 0.1
z = np.linalg.lstsq(A, yp, rcond=None)[0]
assert np.allclose(A.T @ e, 0)
print(x, e, s, z, sep="\n")
