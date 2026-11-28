import numpy as np
n = 4
A = 2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
b = np.array([10.,0,0,0])
x = np.linalg.solve(A,b)
print('Tissue:',x)
assert np.allclose(x,[8,6,4,2])
A = np.array([[2,1,1],[1,2,0],[0,1,2]])
b = np.array([50,40,30])
print('Fractional schedule:',np.linalg.solve(A,b))
slack = b-A@np.array([14,13,8])
print('Slack:',slack)
assert np.array_equal(slack,[1,0,1])
M = np.vstack([np.kron(np.eye(3),np.ones((1,3))),
               np.tile(np.eye(3),(1,3))])
X = np.array([[2,1,3],[1,4,2],[3,2,1]])
Y = np.array([[3,0,3],[0,5,2],[3,2,1]])
assert np.allclose(M@X.ravel(),M@Y.ravel())
print('Measurement rank:',np.linalg.matrix_rank(M))
assert np.linalg.matrix_rank(M)==5
