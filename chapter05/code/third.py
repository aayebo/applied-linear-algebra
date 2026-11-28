import numpy as np

def gs(A, modified):
    Q = np.zeros_like(A)
    R = np.zeros((A.shape[1], A.shape[1]))
    for j in range(A.shape[1]):
        v = A[:, j].copy()
        for i in range(j):
            R[i,j] = Q[:,i] @ (v if modified else A[:,j])
            v -= R[i,j]*Q[:,i]
        R[j,j] = np.linalg.norm(v)
        Q[:,j] = v/R[j,j]
    return Q,R
A = np.vstack((np.ones(3), 1e-7*np.eye(3)))
for modified in (False, True):
    Q,R = gs(A, modified)
    print(modified, np.linalg.norm(Q.T@Q-np.eye(3)),
          np.linalg.norm(A-Q@R))
Q,R = np.linalg.qr(A)
print('Householder QR', np.linalg.norm(Q.T@Q-np.eye(3)))
A = np.tile(np.arange(1.,4.)[:,None], (1,2))
y = np.array([2.,5.,5.])
b = np.linalg.lstsq(A,y,rcond=None)[0]
assert np.allclose(b,27/28)
ridge = np.linalg.lstsq(np.vstack((A,np.sqrt(2)*np.eye(2))),
                       np.r_[y,0,0],rcond=None)[0]
assert np.allclose(ridge,.9)
D = np.diff(np.eye(3),axis=0)
z = np.linalg.solve(np.eye(3)+D.T@D,[2,5,2])
assert np.allclose(z,[2.75,3.5,2.75])
print('Minimum norm, ridge, smoothing:',b,ridge,z)
X = np.c_[np.ones(5),np.arange(5)]
y = np.array([2,4,5,9,8])
Q,R = np.linalg.qr(X)
b = np.linalg.solve(R,Q.T@y)
r = y-X@b
h = np.sum(Q**2,axis=1)
B = np.linalg.solve(R,Q.T)
HC3 = (B*(r/(1-h))**2)@B.T
print('HC3 covariance:',HC3)
for i in range(5):
    keep = np.arange(5)!=i
    bi = np.linalg.lstsq(X[keep],y[keep],rcond=None)[0]
    assert np.isclose(y[i]-X[i]@bi,r[i]/(1-h[i]))
print('PRESS:',sum((r/(1-h))**2))
