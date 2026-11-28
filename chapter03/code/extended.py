import numpy as np
G = np.array([[2,4,6,8],[1,3,5,7],[3,7,11,15]],float)
Gc = G-G.mean(axis=1,keepdims=True)
S = np.array([[-1,0,1],[1,-1,0],[0,1,-1]])
assert np.linalg.matrix_rank(G)==2
assert np.linalg.matrix_rank(Gc)==1
assert np.all(S@np.ones(3)==0)
assert np.all(S.T@np.ones(3)==0)
print('Ranks:',np.linalg.matrix_rank(G),np.linalg.matrix_rank(Gc))
for eps in [1e-2,1e-4,1e-6]:
    H=G.copy(); H[2]+=eps*np.array([1,-1,-1,1])
    s=np.linalg.svd(H,compute_uv=False)
    print(eps,s,[(s>tol).sum() for tol in [1e-3,1e-7]])
assert np.all(S@np.array([2,3,4])==S@np.array([5,6,7]))
