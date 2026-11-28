import numpy as np
X = np.array([[120., 3.], [130., 4.]])
d = X[1] - X[0]
scale = np.array([10., 1.])
print(np.linalg.norm(d))
print(np.linalg.norm(d / scale))
