import numpy as np
from scipy.sparse.linalg import LinearOperator, lsqr
from pathlib import Path
import matplotlib.pyplot as plt
A=np.array([[2,-1,0],[-1,3,-1],[0,-1,2.]])
assert np.allclose(np.linalg.eigvalsh(A),[1,2,4])
n=40
B=np.eye(n)*.6+np.eye(n,k=1)*.2+np.eye(n,k=-1)*.2
z=np.linspace(-1,1,n); X,Y=np.meshgrid(z,z)
truth=((X/.7)**2+(Y/.85)**2<1).astype(float)
truth[(X-.25)**2+(Y-.2)**2<.07**2]+=1
f=lambda x:(B@x.reshape(n,n)@B.T).ravel()
g=lambda y:(B.T@y.reshape(n,n)@B).ravel()
op=LinearOperator((n*n,n*n),matvec=f,rmatvec=g)
rng=np.random.default_rng(7)
u,v=rng.normal(size=(2,n*n))
assert np.allclose(u@f(v),g(u)@v)
y=f(truth.ravel())+.02*rng.normal(size=n*n)
rec=lsqr(op,y,iter_lim=12)[0].reshape(n,n)
M=rng.normal(size=(80,3))@rng.normal(size=(3,20))
mask=rng.random(M.shape)<.75
Z=np.zeros_like(M)
for _ in range(150):
    U,s,V=np.linalg.svd(np.where(mask,M,Z),full_matrices=False)
    Z=(U*np.maximum(s-.4,0))@V
print('Held-out RMSE',np.sqrt(np.mean((Z[~mask]-M[~mask])**2)))
if __name__=='__main__':
    out=Path(__file__).resolve().parents[1]/'figures'
    for name,arrays,titles in [('structured',[truth,y.reshape(n,n),rec],['Synthetic phantom','Blurred and noisy','LSQR, 12 steps']),('completion',[M,np.where(mask,M,np.nan),Z],['Complete truth','Observed entries','Completed matrix'])]:
        fig,ax=plt.subplots(1,3,figsize=(9,3))
        for a,d,t in zip(ax,arrays,titles):
            a.imshow(d,cmap='gray' if name=='structured' else 'viridis',aspect='auto');a.set_title(t,fontsize=10);a.axis('off')
        fig.tight_layout();fig.savefig(out/(name+'.pdf'));plt.close(fig)
