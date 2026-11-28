import numpy as np
S = np.array([[1,1,0],[1,4,0],[0,0,1.]])
y = np.array([10,14,13.]); X = np.ones((3,1))
L = np.linalg.cholesky(S)
Z = np.linalg.solve(L,X); w = np.linalg.solve(L,y)
b = np.linalg.lstsq(Z,w,rcond=None)[0]
print('GLS mean:', b)
assert np.allclose(b,11.5)
t = np.tile([-1,0,1],2); g = np.repeat([0,1],3)
A = np.column_stack([np.ones(6),t,g]); B = np.column_stack([A,t*g])
y = np.array([10,12,15,11,15,16.])
def fit(X,y):
    b = np.linalg.lstsq(X,y,rcond=None)[0]
    r = y-X@b
    return b,r,r@r
b,r,s0 = fit(A,y); c,e,s1 = fit(B,y)
print('Nested SSE:',s0,s1,'F:',(s0-s1)/(s1/2))
Q,_ = np.linalg.qr(A); h = np.sum(Q**2,axis=1)
D = r**2/(3*(s0/3))*h/(1-h)**2
for i in range(6):
    keep = np.arange(6)!=i
    bd,_,_ = fit(A[keep],y[keep])
    assert np.allclose(D[i],np.sum((A@(b-bd))**2)/s0)
print('Cook distances:',D)
