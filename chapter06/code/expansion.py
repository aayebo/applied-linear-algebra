import numpy as np
from scipy.linalg import expm
P = np.array([[.9,.2],[.1,.8]])
assert np.allclose(P@P-1.7*P+.7*np.eye(2),0)
A = np.array([[-1,0,0],[1,-1,0],[0,1,-1]])
t = 2.
assert np.allclose(expm(t*A)[:,0],np.exp(-t)*np.array([1,t,t*t/2]))
C = np.array([[4,2],[2,4]])
assert np.allclose(np.linalg.eigvalsh(C),[2,6])
Q = np.array([[.6,.2],[.2,.5]])
R = np.array([[.15,.2],[.05,.1]])
F = np.linalg.solve(np.eye(2)-Q,np.eye(2))
assert np.allclose(F.sum(axis=0),[4.375,3.75])
assert np.allclose((R@F).sum(axis=0),1)
print(F, R@F, sep='\n')
