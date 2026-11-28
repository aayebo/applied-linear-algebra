import numpy as np
A=np.array([[1.,0.],[0.,1.],[1.,1.]])
y=np.array([3.,5.,9.])
x=np.linalg.lstsq(A,y,rcond=None)[0]
print(x, y-A@x)
C=np.linalg.solve(A.T@A,np.eye(2))
print(C)
B=np.vstack([A,[1,-1]])
print(B.T@B)
print(np.linalg.lstsq(A,[3,5,8.8],rcond=None)[0])
assert np.allclose(A.T@(y-A@x),0)
