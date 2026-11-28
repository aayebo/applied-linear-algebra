import numpy as np

def design(t):
    a = 2*np.pi*np.asarray(t)/24
    return np.column_stack((np.ones(len(a)),np.cos(a),np.sin(a)))

F = design([0,6,12,18])
y = np.array([74,67,66,73])
b = np.linalg.lstsq(F,y,rcond=None)[0]
print('Coefficients:',b)
assert np.allclose(b,[70,4,-3])
a = 2*np.pi*np.arange(4)/4
assert np.allclose(np.cos(a),np.cos(5*a))
for t in ([0,6,12,18],[0,12,0,12],[0,1,2,3],[0,8,16,20]):
    M = design(t)
    print(t,np.linalg.matrix_rank(M,tol=1e-10),np.linalg.svd(M,compute_uv=False))
E = np.array([[1,0,0],[1,1,1],[1,2,4]])
C = np.array([[10,12,22],[2,1,3],[0,1,1]])
assert np.linalg.matrix_rank(E@C)==2
assert np.allclose(np.linalg.solve(E,[12,14,18]),[12,1,1])
