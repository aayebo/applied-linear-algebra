import numpy as np
P = np.array([[1,-1],[0,0]])
x = np.array([8,3])
print(P@x, (np.eye(2)-P)@x)
assert np.allclose(P@P,P)
X = np.array([[120,80],[135,85],[110,70]])
A = np.array([[1,-1],[1/3,2/3]])
Y = X@A.T
print(Y)
assert np.allclose(np.linalg.solve(A,Y.T).T,X)
print(2+8*.05-.1, 1.9*1.05**4)
X = np.array([[2,4,6],[4,8,10],[6,10,14]])
A = np.array([[1,1,0],[0,1,1]])/2
Y = A@X@A.T
K = np.kron(A,A)
print(Y, np.linalg.matrix_rank(K))
assert np.allclose(K@X.ravel(order='F'),Y.ravel(order='F'))
assert np.allclose(Y,[[4.5,7],[7,10.5]])
