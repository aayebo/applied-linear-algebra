import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
out = Path(__file__).resolve().parents[1]/'figures'
h = np.logspace(-16,-2,100)
ref = h/(np.sqrt(1+h)+1)
err = abs((np.sqrt(1+h)-1)-ref)/ref
plt.figure(figsize=(6,2.7))
plt.loglog(h,np.maximum(err,1e-17),color='#176B70')
plt.xlabel('Increment h'); plt.ylabel('Relative difference')
plt.tight_layout(); plt.savefig(out/'cancellation.pdf'); plt.close()
A = np.array([[3.,1],[1,2]])
b = np.array([5.,5]); x = np.array([.9,2.1])
x += np.linalg.solve(A,b-A@x)
assert np.allclose(x,[1,2])
n=64; I=np.eye(n)
A=.5*I+.25*(np.roll(I,1,axis=0)+np.roll(I,-1,axis=0))
D=np.diff(I,axis=0); t=np.arange(n)
truth=np.exp(-((t-24)/9)**2)+.5*np.exp(-((t-44)/1.5)**2)
b=A@truth+np.random.default_rng(7).normal(0,.02,n)
assert np.allclose(A@((-1.)**t),0)
plt.figure(figsize=(7,3))
plt.plot(t,truth,label='Truth',color='#123447')
plt.plot(t,b,'.',label='Measured',color='gray',ms=3)
for lam,c in [(.001,'#B67C25'),(.1,'#176B70')]:
    x=np.linalg.lstsq(np.vstack([A,np.sqrt(lam)*D]),np.r_[b,np.zeros(n-1)],rcond=None)[0]
    plt.plot(t,x,label=f'lambda={lam}',color=c)
    print(lam,np.linalg.norm(x-truth)/np.linalg.norm(truth))
plt.legend(ncol=2); plt.xlabel('Spatial index'); plt.ylabel('Signal')
plt.tight_layout(); plt.savefig(out/'deblur.pdf'); plt.close()
