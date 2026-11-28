import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
A=np.array([[2,1],[1,2]])
x=np.array([3,1]); print('Sensor output:', A@x)
assert np.allclose(np.linalg.solve(A,A@x),x)
R=np.array([[0,-1],[1,0]])
P=np.array([[1,1],[1,-1]])
print('Basis representation:',np.linalg.solve(P,A@P))
assert np.allclose(R.T@R,np.eye(2))
X=np.array([[0,0],[2,0],[0,1],[2,1]])
Y=X@R.T+np.array([4,2])
D=np.column_stack([X,np.ones(len(X))]); B=np.linalg.lstsq(D,Y,rcond=None)[0]
print('Affine coefficients:',B); assert np.allclose(D@B,Y)
fig,ax=plt.subplots(figsize=(6,4)); order=[0,1,3,2,0]
ax.plot(*X[order].T,'o-',label='Source',color='#176b70'); ax.plot(*Y[order].T,'s-',label='Target',color='#b67c25'); ax.set_aspect('equal'); ax.set_xlabel('x (arbitrary units)'); ax.set_ylabel('y (arbitrary units)'); ax.legend(); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(Path(__file__).resolve().parents[1]/'figures/geometry.pdf')
