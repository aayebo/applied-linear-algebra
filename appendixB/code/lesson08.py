import numpy as np
P = np.array([[.9,.2],[.1,.8]])
x = np.array([1.,0.])
for step in range(3):
    x = P @ x
    print(x)
print(np.linalg.eigvals(P))
