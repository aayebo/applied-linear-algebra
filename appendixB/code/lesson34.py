import numpy as np
X = np.diag([2.,1.]); y = np.array([4.,2.])
for lam in [0,1,4]:
    print(np.linalg.solve(X.T@X+lam*np.eye(2),X.T@y))
