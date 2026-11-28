import numpy as np
from scipy.linalg import eigh, expm, solve_continuous_lyapunov
M = np.diag([2., 1.])
K = np.array([[4., -2.], [-2., 3.]])
lam, V = eigh(K, M)
assert np.allclose(lam, [1, 4])
assert np.allclose(V.T @ M @ V, np.eye(2))
A = np.array([[-1., 6.], [0., -2.]])
H = solve_continuous_lyapunov(A.T, -np.eye(2))
assert np.allclose(H, [[.5, 1], [1, 3.25]])
t = np.log(2)
x = expm(t*A) @ [0, 1]
assert np.allclose(x, [1.5, .25])
F = np.array([[-2., 1.], [1., -2.]])
steady = np.linalg.solve(F, [-3., 0.])
assert np.allclose(steady, [2, 1])
G = np.array([[-2., 0., 0.], [1., -2., 0.], [0., 1., -1.]])
for C in [np.ones(3), np.array([0., 0., 1.])]:
    O = np.vstack([C, C@G, C@G@G])
    print('Observability rank:', np.linalg.matrix_rank(O))
assert np.allclose(np.ones(3)@G, -np.ones(3))
print('Generalized eigenvalues:', lam, 'Lyapunov matrix:', H)
