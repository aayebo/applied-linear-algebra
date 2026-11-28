import numpy as np
A = np.array([[2,1,1],[1,3,1],[1,1,4]], float)
b = np.array([9,10,11])
x = np.linalg.solve(A,b)
assert np.allclose(x, np.array([47,32,27])/17)
print('Calibration:', x, 'residual:', np.linalg.norm(A@x-b))
print('Change:', np.linalg.solve(A,[1,0,0]))
D = np.diag([.001,1]); B = np.diag([1000,1])
print('Condition numbers:', np.linalg.cond(B,np.inf),np.linalg.cond(B@D,np.inf))
for loss in [0,.25,1]:
    n=4
    T=np.diag(np.full(n,2+loss))-np.eye(n,k=1)-np.eye(n,k=-1)
    rhs=np.array([10,0,0,0])
    u=np.linalg.solve(T,rhs)
    assert np.all(u>=0) and np.allclose(T@u,rhs)
    print(loss,u)
