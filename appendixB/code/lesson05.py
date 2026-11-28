import numpy as np
A = np.array([[2.,1.],[1.,3.]])
b = np.array([10.,10.])
x = np.linalg.solve(A,b)
print(x)
print(np.linalg.norm(b-A@x))
print(np.linalg.cond(A))
