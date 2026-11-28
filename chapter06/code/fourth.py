import numpy as np
from scipy.linalg import solve_discrete_lyapunov
A = np.diag([.8, .5])
H = solve_discrete_lyapunov(A.T, np.eye(2))
assert np.allclose(H-A.T@H@A, np.eye(2))
A = np.array([[.5,0],[.25,.5]])
B = np.array([[1],[0]])
R = np.hstack((A@B,B))
C = np.array([[0,1]])
O = np.vstack((C,C@A))
assert np.allclose(np.linalg.solve(R,[1,1]),[4,-1])
assert np.allclose(np.linalg.solve(O,[2,1.5]),[2,2])
print('Gramians:', R@R.T, O.T@O)
U = np.array([[.5,1],[0,.5]])
M = U.T@U
print('Period eigenvalues:', np.linalg.eigvalsh(M))
assert np.max(np.linalg.eigvalsh(M)) > 1
for h in [.1,.25]:
    print(h, np.exp(-10*h), 1-10*h, 1/(1+10*h))
