import numpy as np
A = np.diag([4., 2., 1.])
U, s, Vh = np.linalg.svd(A, full_matrices=False)
B = (U[:, :2] * s[:2]) @ Vh[:2, :]
print(s)
print(np.linalg.norm(A-B))
print(np.allclose((U*s) @ Vh, A))
