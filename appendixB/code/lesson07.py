import numpy as np
t = np.arange(4.)
y = np.array([8.,6.,5.,3.])
X = np.column_stack([np.ones(4),t])
beta = np.linalg.lstsq(X,y,rcond=None)[0]
r = y-X@beta
print(beta)
print(X.T@r)
print(r@r)
