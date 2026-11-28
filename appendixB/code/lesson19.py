import numpy as np
a = np.array([1., 2., 3.])
c = a.reshape(-1, 1)
print(c.shape, c.T.shape)
print(c @ c.T)
print(a @ a)
