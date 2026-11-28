import numpy as np
A = np.array([[1,0,1],[0,1,1],[1,1,2.]])
z = np.array([-1,-1,1])
print('Singular values:', np.linalg.svd(A, compute_uv=False))
print('Rank:', np.linalg.matrix_rank(A))
assert np.allclose(A @ z, 0)
assert np.allclose(A.T @ z, 0)
for t in [0,1,3]:
    assert np.allclose(A @ [3-t,4-t,t], [3,4,7])
D = np.column_stack([np.ones(4), [0,0,1,1]])
y = np.array([4,6,8,10])
beta = np.linalg.lstsq(D,y,rcond=None)[0]
print('Reference coefficients:', beta)
assert np.allclose(beta,[5,4])
