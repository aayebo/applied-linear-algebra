import numpy as np
from scipy.linalg import lu, cholesky, solve_triangular
from scipy.sparse import diags
from scipy.sparse.linalg import cg
A = np.array([[2.,1,0],[4,3,1],[2,2,3]])
b = np.array([4.,13,15])
P,L,U = lu(A) # SciPy convention: A = P L U
x = solve_triangular(U, solve_triangular(L,P.T@b,lower=True))
assert np.allclose(A@x,b)
print('LU solution:',x)
C = np.array([[4.,2],[2,5]])
L = cholesky(C,lower=True)
assert np.allclose(L@L.T,C)
X = np.column_stack((np.ones(3),[-1,0,1]))
y = np.array([2.,4,5])
Q,R = np.linalg.qr(X)
print('QR coefficients:',np.linalg.solve(R,Q.T@y))
A = np.diag([1.,.1]); b = np.array([2.,.3])
U,s,Vt = np.linalg.svd(A,full_matrices=False)
lam = .01
x = Vt.T @ ((s/(s*s+lam))*(U.T@b))
assert np.allclose(x,[2/1.01,1.5])
print('Ridge:',x)
n=100
D=diags([-np.ones(n-1),3*np.ones(n),-np.ones(n-1)],[-1,0,1])
b=np.ones(n)
x,info=cg(D,b,rtol=1e-10)
assert info==0 and np.linalg.norm(D@x-b)<1e-8
