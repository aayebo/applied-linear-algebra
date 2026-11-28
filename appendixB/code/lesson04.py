import numpy as np
A = np.array([[2.,1.],[1.,3.]])
x = np.array([4.,2.])
print(A.shape)
print(A @ x)
print(A.T @ A)
