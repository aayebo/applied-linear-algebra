import numpy as np
A = np.array([[2.,1.],[1.,3.]])
b = np.array([7.,11.])
x = np.linalg.solve(A,b)
assert np.linalg.norm(A@x-b)<1e-10
print(x, np.__version__)
