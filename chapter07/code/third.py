import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import cg, spsolve
n = 100
L = diags([-np.ones(n-1), np.r_[1, np.full(n-2,2),1], -np.ones(n-1)], [-1,0,1], format='csr')
D = diags(np.geomspace(1,20,n))
A = D @ (L + diags(np.ones(n))) @ D
b = np.zeros(n); b[0] = 1
ref = spsolve(A,b)
M = diags(1/A.diagonal())
histories = []
for pre in (None,M):
    history = [1.0]
    x, info = cg(A,b,M=pre,rtol=1e-9, maxiter=2000,
                 callback=lambda x: history.append(np.linalg.norm(b-A@x)))
    assert info == 0 and np.linalg.norm(x-ref) < 1e-7
    histories.append(history)
rng = np.random.default_rng(7)
X = rng.normal(size=(120,4)) @ rng.normal(size=(4,60)) + .2*rng.normal(size=(120,60))
Q,_ = np.linalg.qr(X @ rng.normal(size=(60,10)))
Q,_ = np.linalg.qr(X @ (X.T @ Q))
U,s,Vt = np.linalg.svd(Q.T@X,full_matrices=False)
X4 = (Q@U[:,:4]*s[:4])@Vt[:4]
exact = np.linalg.svd(X,compute_uv=False)
assert np.linalg.norm(X-X4) >= np.linalg.norm(exact[4:])-1e-8
print('Iterations:', [len(h)-1 for h in histories])
print('Randomized relative error:',np.linalg.norm(X-X4)/np.linalg.norm(X))
