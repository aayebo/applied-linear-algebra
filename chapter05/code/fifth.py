import numpy as np
X=np.column_stack((np.ones(3),[-1,0,1]))
Y=np.array([[9,5],[12,8],[15,7]])
B=np.linalg.lstsq(X,Y,rcond=None)[0]
E=Y-X@B
assert np.allclose(X.T@E,0)
assert np.isclose(np.sum(E**2),8/3)
b=np.array([-2,-1,0,0,1,2]); g=np.repeat([0,1],3)
X=np.column_stack((np.ones(6),b,g))
y=np.array([96,98,100,97,99,101])
assert np.allclose(np.linalg.lstsq(X,y,rcond=None)[0],[100,2,-3])
V=np.eye(3)+4*np.ones((3,3))
assert np.allclose(np.linalg.solve(V,np.eye(3)),np.eye(3)-4/13*np.ones((3,3)))
t=np.arange(5); y=np.array([2,4,7,6,8])
B=np.column_stack((np.ones(5),t,np.maximum(t-1,0),np.maximum(t-2,0)))
D=np.diag([0,0,1,1])
for lam in [0,1,100]:
    M=B.T@B+lam*D
    S=B@np.linalg.solve(M,B.T)
    print(lam,S@y,np.trace(S))
A=np.array([[1,1],[1,1.01]]); y=np.array([5,5.05]); x0=np.array([2.5,2.5])
assert np.allclose(np.linalg.solve(A,y),[0,5])
for lam in [.001,.1,1]:
    x=np.linalg.solve(A.T@A+lam*np.eye(2),A.T@y+lam*x0)
    print(lam,x,np.linalg.norm(A@x-y))
