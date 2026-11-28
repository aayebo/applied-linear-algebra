import numpy as np
Rx = np.array([[1,0,0],[0,0,-1],[0,1,0]])
Rz = np.array([[0,-1,0],[1,0,0],[0,0,1]])
v = np.array([2,1,0])
a, b = Rz@Rx@v, Rx@Rz@v
print(a,b)
assert np.array_equal(a,[0,2,1])
assert np.array_equal(b,[-1,0,2])
assert np.allclose(Rz.T@Rz,np.eye(3))
assert np.array_equal(Rz.T@np.array([3,4,2]),[4,-3,2])
w = np.array([3,1,3,1])/8
intensity = w@np.array([20,40,60,80])
assert intensity == 45
M = np.array([[1,1,1,0,0],[0,1,1,1,0],[0,0,1,1,1]])/3
K = np.array([[1,0],[0,1],[-1,-1],[1,0],[0,1]])
assert np.linalg.matrix_rank(M)==3
assert np.allclose(M@K,0)
print(intensity,M@np.array([70,73,69,75,73]))
