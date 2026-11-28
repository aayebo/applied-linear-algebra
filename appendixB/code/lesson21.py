import numpy as np
from scipy.linalg import null_space
A = np.array([[1., 2.], [2., 4.], [3., 6.]])
N = null_space(A)
print(np.linalg.matrix_rank(A), N.shape)
print(np.allclose(A @ N, 0))
