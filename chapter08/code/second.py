import numpy as np
from scipy.special import expit
from sklearn.metrics import roc_auc_score
rng=np.random.default_rng(802)
X=rng.normal(size=(300,8)); X[:,1:4]+=X[:,[0]]
y=2*X[:,0]-X[:,4]+rng.normal(size=300)
b=rng.binomial(1,expit(-.5+X[:,0]-X[:,4]))
def scale(A,B):
    m=A.mean(0); s=A.std(0); return (A-m)/s,(B-m)/s
def enet(A,y,l1,l2):
    c=np.zeros(A.shape[1]); z=y-y.mean()
    for _ in range(1000):
        old=c.copy()
        for j in range(len(c)):
            x=A[:,j]; r=z-A@c+x*c[j]; v=x@r
            c[j]=np.sign(v)*max(abs(v)-l1,0)/(x@x+l2)
        if np.max(abs(c-old))<1e-9: break
    return c
folds=np.array_split(rng.permutation(240),5)
pen=[.1,1,10,30]; errors=[]
for l in pen:
    e=[]
    for v in folds:
        t=np.setdiff1d(np.arange(240),v)
        A,B=scale(X[t],X[v]); c=enet(A,y[t],l,l)
        e.extend((y[v]-y[t].mean()-B@c)**2)
    errors.append(np.mean(e))
l=pen[np.argmin(errors)]
A,B=scale(X[:240],X[240:]); c=enet(A,y[:240],l,l)
w=A.T@(y[:240]-y[:240].mean()); w/=np.linalg.norm(w)
t=A@w; q=t@(y[:240]-y[:240].mean())/(t@t)
print('penalty, elastic net RMSE, PLS RMSE',l,np.sqrt(np.mean((y[240:]-y[:240].mean()-B@c)**2)),np.sqrt(np.mean((y[240:]-y[:240].mean()-B@w*q)**2)))
A=np.c_[np.ones(240),A]; B=np.c_[np.ones(60),B]
D=np.diag([0]+[1]*8); c=np.zeros(9)
for _ in range(50):
    p=expit(A@c); g=A.T@(p-b[:240])+D@c
    step=np.linalg.solve(A.T@(p[:,None]*(1-p[:,None])*A)+D,g)
    c-=step
    if np.linalg.norm(step)<1e-9: break
assert np.linalg.norm(A.T@(expit(A@c)-b[:240])+D@c)<1e-6
p=expit(B@c)
print('logistic AUC, Brier',roc_auc_score(b[240:],p),np.mean((p-b[240:])**2))
