import numpy as np
from numpy.linalg import svd, norm
rng = np.random.default_rng(71)
def mode(X, M, axis):
    return np.moveaxis(np.tensordot(M, X, axes=(1, axis)), 0, axis)
def tucker(X, ranks):
    U = [svd(np.moveaxis(X,i,0).reshape(X.shape[i],-1),
             full_matrices=False)[0][:,:r] for i,r in enumerate(ranks)]
    G = X.copy()
    for i,u in enumerate(U): G = mode(G,u.T,i)
    for i,u in enumerate(U): G = mode(G,u,i)
    return G
S = np.einsum('ia,ja,ka->ijk',rng.normal(size=(30,2)),
              rng.normal(size=(12,2)),rng.normal(size=(20,2)))
X = S + .2*rng.normal(size=S.shape)
assert np.allclose(tucker(S,[2]*3),S)
print('Tucker relative error',norm(tucker(X,[2]*3)-S)/norm(S))
z = rng.normal(size=100)
D = np.column_stack((z+.3*rng.normal(size=100),
                     2*z+.3*rng.normal(size=100)))
D -= D.mean(axis=0)
def slopes(D):
    D = D-D.mean(axis=0)
    v = svd(D,full_matrices=False)[2][-1]
    return D[:,0]@D[:,1]/(D[:,0]@D[:,0]), -v[0]/v[1]
print('OLS and TLS',slopes(D))
A = rng.normal(size=(8,3)); a = rng.normal(size=8)
U,s,Vt = svd(A,full_matrices=False)
p = U.T@a; h = a-U@p; eta = norm(h)
K = np.block([[np.diag(s),p[:,None]],
              [np.zeros((1,len(s))),np.array([[eta]])]])
assert np.allclose(svd(K,compute_uv=False),
                   svd(np.column_stack((A,a)),compute_uv=False))
boot = [slopes(D[rng.integers(0,len(D),len(D))])[1]
        for _ in range(500)]
print('TLS bootstrap percentiles',np.quantile(boot,[.025,.975]))
