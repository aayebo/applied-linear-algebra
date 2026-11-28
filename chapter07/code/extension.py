import numpy as np
from scipy.linalg import solve_triangular
rng = np.random.default_rng(72)
B = np.diag([2., 4.]); E = np.array([1., 2.])
w = np.linalg.solve(B, [3., 6.])
z = np.linalg.solve(B, E)
y = (8-E@w)/(5-E@z)
assert np.allclose(np.r_[w-z*y,y], 1)
L = np.array([[2.,0,0],[1,2,0],[0,1,1]])
W = rng.normal(size=(3,2000)); Z = L@W
print('Whitened covariance:', np.cov(solve_triangular(L,Z,lower=True)))
t = np.linspace(0, 2*np.pi,60)
S = rng.normal(size=(40,2))@np.vstack([np.sin(t),np.cos(2*t)])
Y = S + .5*rng.normal(size=S.shape)
U,s,Vt = np.linalg.svd(Y,full_matrices=False)
for k in [1,2,5,10]:
    X = (U[:,:k]*s[:k])@Vt[:k]
    print(k,np.linalg.norm(X-S)/np.linalg.norm(S))
