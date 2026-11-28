import numpy as np
from scipy.optimize import least_squares, nnls

t = np.array([0., 1., 2.])
y = np.array([8., 4., 2.])
def pred(p):
    return p[0]*np.exp(-p[1]*t)
p = least_squares(lambda p: pred(p)-y, [6., 0.],
                  bounds=([0, 0], [np.inf, np.inf])).x
assert np.allclose(p, [8, np.log(2)], atol=1e-6)
print('Clearance:', p)
A = np.array([[1.,1.],[0.,1.],[1.,0.]])
y = np.array([1.,-1.,2.])
x = nnls(A,y)[0]
assert np.allclose(x,[1.5,0])
print('Mixture:', x, 'gradient:', A.T@(A@x-y))
B = np.array([[1.,1.],[1.,-1.]])
assert np.allclose(np.linalg.lstsq(B,[10,0],rcond=None)[0],[5,5])
y = np.array([10.,11.,12.,30.])
m = y.mean()
for _ in range(200):
    w = 2/np.maximum(2,np.abs(y-m))
    new = np.average(y,weights=w)
    if abs(new-m)<1e-10: break
    m = new
assert np.isclose(new,35/3)
print('Huber location:',new)
t = np.arange(5.)
X = np.column_stack([np.ones(5),t,np.maximum(t-2,0)])
b = np.linalg.lstsq(X,[2,4,6,7,8],rcond=None)[0]
assert np.allclose(b,[2,2,-1])
print('Spline:',b)
for t in [np.repeat([0.,1.],3),np.linspace(0,1,6)]:
    print('Slope variance / sigma^2:',1/np.sum((t-t.mean())**2))
