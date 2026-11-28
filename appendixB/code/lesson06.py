import numpy as np
X = np.array([[1.,2.],[2.,4.],[3.,6.]])
print(np.linalg.matrix_rank(X))
R = np.array([[0.,-1.],[1.,0.]])
print(R @ np.array([3.,4.]))
