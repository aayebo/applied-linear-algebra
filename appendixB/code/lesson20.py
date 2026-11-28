import numpy as np
A = np.array([[1., 1.], [1., 1.001]])
b = A @ np.ones(2)
x = np.linalg.solve(A, b)
z = np.linalg.solve(A, b + [0., .001])
print(np.linalg.cond(A))
print(x, z)
print(np.linalg.norm(A @ z - b))
