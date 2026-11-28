import numpy as np
x = np.arange(4.)
y = np.array([2.,4.,5.,8.])
A = np.column_stack((np.ones(4), x))
b = np.linalg.lstsq(A,y,rcond=None)[0]
Q,R = np.linalg.qr(A)
assert np.allclose(b,np.linalg.solve(R,Q.T@y))
r = y-A@b
assert np.allclose(A.T@r,0)
print('Coefficients:',b,'SSE:',r@r)
print('Leverage:',np.sum(Q**2,axis=1))
w = np.array([1.,1.,1.,.25])
bw = np.linalg.lstsq(A*np.sqrt(w)[:,None],y*np.sqrt(w),rcond=None)[0]
print('Weighted coefficients:',bw)
assert np.allclose(A.T@(w*(y-A@bw)),0)
