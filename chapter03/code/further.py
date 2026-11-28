import numpy as np
rank = lambda a: np.linalg.matrix_rank(a, tol=1e-10)
C = np.array([[1,2],[2,1],[3,3],[4,5]])
R = np.array([[1,0,1,2],[0,1,1,1]])
A = C @ R
S = np.array([[-1,1,0],[1,-1,0],[0,0,-1],[0,0,1]])
Sb = np.column_stack((S,[0,-1,1,0]))
M = np.array([[1,1,1,0,0,0],[0,0,0,1,1,1],
              [1,0,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,0,1]])
N = np.array([[1,0],[0,1],[-1,-1],[-1,0],[0,-1],[1,1]])
D = np.eye(6)
assert np.all(M @ N == 0)
values = [rank(a) for a in (A,S,Sb,M,np.vstack((M,D[[0,1]])),np.vstack((M,D[[0,3]])))]
print(values)
assert values == [2,2,3,4,6,5]
X = np.random.default_rng(3).normal(size=(4,6))
assert rank(X-X.mean(axis=0)) == 3
