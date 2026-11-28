import numpy as np
from scipy.linalg import expm, solve_discrete_lyapunov
L = np.array([[1,-1,0],[-1,2,-1],[0,-1,1.]])
assert np.allclose(np.linalg.eigvalsh(L), [0,1,3])
x = expm(-L) @ [3,0,0]
assert np.isclose(x.sum(),3)
A = np.diag([.8,.5])
Q = np.array([[1,.3],[.3,1]])
S = solve_discrete_lyapunov(A,Q)
assert np.allclose(S,A@S@A.T+Q)
X = np.array([[1,0,1],[0,1,1.]])
Y = np.array([[.8,.1,.9],[0,.5,.5]])
fit = np.linalg.lstsq(X.T,Y.T,rcond=None)[0].T
assert np.allclose(fit,[[.8,.1],[0,.5]])
rng = np.random.default_rng(602)
p = np.mean(np.abs(rng.normal(.95,.04,10000))>1)
print(x,S,fit,p,np.sqrt(p*(1-p)/10000))
