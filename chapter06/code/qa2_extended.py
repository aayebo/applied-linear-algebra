import numpy as np
A = np.array([[0.8, 0.2], [0.3, 0.7], [0.5, 0.5]], dtype=float)
y = np.array([0.74, 0.59, 0.65], dtype=float)
x = np.linalg.lstsq(A, y, rcond=None)[0]
e = y - A @ x
s = np.linalg.svd(A, compute_uv=False)
yp = y.copy(); yp[-1] += 0.1
z = np.linalg.lstsq(A, yp, rcond=None)[0]
assert np.allclose(A.T @ e, 0)
print(x, e, s, z, sep="\n")
