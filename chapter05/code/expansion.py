import numpy as np
from scipy.stats import t
x = np.arange(-2., 3.)
y = np.array([15, 11, 10, 13, 21.])
B = np.column_stack([np.ones(5), x, x*x-2])
c = (B.T @ y) / np.sum(B*B, axis=0)
A = np.column_stack([np.ones(5), x, x*x])
b = np.linalg.lstsq(A, y, rcond=None)[0]
assert np.allclose(B @ c, A @ b)
assert np.allclose(A.T @ (y-A@b), 0)
print('Orthogonal coefficients:', c)
print('Ordinary coefficients:', b)
print('SSE:', np.sum((y-A@b)**2))
x = np.arange(4.)
y = np.array([2, 4, 5, 8.])
X = np.column_stack([np.ones(4), x])
Q, R = np.linalg.qr(X)
b = np.linalg.solve(R, Q.T @ y)
s = np.linalg.norm(y-X@b)/np.sqrt(2)
a = np.array([1., 2.])
h = np.linalg.norm(np.linalg.solve(R.T, a))**2
crit = t.ppf(.975, 2)
for extra in [0, 1]:
    margin = crit*s*np.sqrt(h+extra)
    print('Interval:', a@b-margin, a@b+margin)
