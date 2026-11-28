import numpy as np
P = np.array([[.9, .2], [.1, .8]])
p = np.array([1., 0.])
for step in range(5):
    p = P @ p
print(p, p.sum())
print(P @ np.array([2/3, 1/3]))
