import numpy as np
R = np.array([[0,-1,0],[1,0,0],[0,0,1]])
b = np.array([10,20,30])
p = R @ [2,3,4] + b
print('World point:', p)
assert np.allclose(p,[7,22,34])
D = np.array([[0,0,1],[1,0,1],[0,1,1],[1,1,1]])
Y = np.array([[0,0],[1,0],[0,1],[1.2,1]])
B = np.linalg.lstsq(D,Y,rcond=None)[0]
E = Y-D@B
print('Coefficients:', B, 'Residuals:', E)
assert np.allclose(E[:,0],[.05,-.05,-.05,.05])
Q = np.array([[1,-1],[1,1]])/np.sqrt(2)
K = Q.T @ np.diag([4,1]) @ Q
print('Stiffness:', K)
assert np.allclose(K,[[2.5,-1.5],[-1.5,2.5]])
C = np.array([[1,0,0],[1,1,0],[0,1,1],[0,0,1]])/2
y = C @ [2,4,8]
print('Full convolution:', y)
assert np.allclose(y,[1,3,6,4])
for n in [4,5]:
    M = (np.eye(n)+np.roll(np.eye(n),1,axis=0))/2
    print('Circular rank:', n, np.linalg.matrix_rank(M))
    assert np.linalg.matrix_rank(M)==n-(n%2==0)
