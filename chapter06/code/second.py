import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson
C = np.array([[4., 2.], [2., 4.]])
x = np.array([1., 0.])
for k in range(15):
    z = C @ x
    x = z / np.linalg.norm(z)
lam = x @ C @ x
assert abs(lam - 6) < 1e-10
K = np.array([[.8, .4], [.3, .7]])
rho = lambda A: max(abs(np.linalg.eigvals(A)))
E = np.array([[0., 1.], [0., 0.]])
h = 1e-5
assert abs((rho(K+h*E)-rho(K-h*E))/(2*h)-3/7)<1e-8
G = np.array([[-.5,.1,0],[.3,-.4,0],[.2,.3,0]])
q, t = .5, 7
B = np.eye(3)+G/q
power = np.eye(3)
U = np.zeros((3,3))
for k in range(31):
    U += poisson.pmf(k,q*t)*power
    power = B @ power
assert np.allclose(U,expm(t*G))
assert np.allclose(U.sum(axis=0),1)
F = np.linalg.solve(-G[:2,:2],np.eye(2))
print(lam, F.sum(axis=0), U[:,0])
print(rho(K@np.diag([.8,1])),rho(K@np.diag([1,.8])))
