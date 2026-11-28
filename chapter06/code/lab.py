import numpy as np
from scipy.linalg import expm
A = np.array([[3.,1.],[1.,3.]])
w,Q = np.linalg.eigh(A)
assert np.allclose(A@Q,Q*w)
assert np.allclose(Q.T@Q,np.eye(2))
P = np.array([[.9,.2],[.1,.8]])
pi = np.array([2/3,1/3])
assert np.allclose(P@pi,pi)
for k in [0,3,5,30]:
    x = np.linalg.matrix_power(P,k)@np.array([1.,0.])
    assert np.allclose(x,pi+.7**k*(np.array([1.,0.])-pi))
    print(k,x)
T = np.array([[-2.,0.],[1.,-1.]])
for t in [0,.5,1,2]:
    x = expm(t*T)@np.array([8.,0.])
    assert np.allclose(x,[8*np.exp(-2*t),8*(np.exp(-t)-np.exp(-2*t))])
K = np.array([[.8,.4],[.3,.7]])
assert np.isclose(max(abs(np.linalg.eigvals(K))),1.1)
print('Checks passed')
