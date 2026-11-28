import numpy as np
A = np.array([[1,0,1,2],[0,1,1,-1],[1,1,2,1],[2,0,2,4],[0,2,2,-2]])
N = np.array([[-1,-2],[-1,1],[1,0],[0,1]])
b = np.array([6,3,9,12,6])
assert np.linalg.matrix_rank(A, tol=1e-10)==2
assert np.allclose(A@N,0)
for x in ([6,3,0,0],[3,3,1,1]):
    assert np.allclose(A@x,b)
X = np.array([[1,0,0,0],[1,1,0,0],[1,0,1,0],[1,1,1,1]])
assert np.linalg.matrix_rank(X[:3])==3
u=np.array([-1,-1,1,1]); w=np.array([-1,1,-1,1])
for eps in [0.1,0.01,0.001]:
    B=np.column_stack([u,u+eps*w])
    beta=np.linalg.lstsq(B,3*u+.02*w,rcond=None)[0]
    assert np.allclose(beta,[3-.02/eps,.02/eps])
    print(eps,beta)
