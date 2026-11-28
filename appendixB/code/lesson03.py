import numpy as np
a = np.array([1., 2., 3.])
b = np.array([2., 3., 4.])
print(a @ b)
print(np.linalg.norm(a-b))
print(a[:2])
