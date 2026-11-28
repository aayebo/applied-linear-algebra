import numpy as np
A = np.array([[2,1,0],[4,5,1],[2,4,4]],float)
b = np.array([4,17,22])
B = np.column_stack([b,2*b])
X = np.linalg.solve(A,B)
print(X, 'residual:', np.linalg.norm(B-A@X))
assert np.allclose(X, [[1,2],[2,4],[3,6]])
for q in [.1,.2]:
    M = np.array([[1,-q],[-.25,1]])
    x,y = np.linalg.solve(M,[60,20])
    print(q,x,y)
    assert np.isclose(.75*x+(1-q)*y,80)
for e in [.1,.01,.001]:
    M = np.array([[1,1],[1,1+e]])
    z = np.linalg.solve(M,M@np.ones(2)+[0,.001])
    print(e,np.linalg.cond(M,np.inf),z)
    assert np.allclose(z,[1-.001/e,1+.001/e])
