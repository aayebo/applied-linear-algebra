import numpy as np
from scipy.special import expit
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, brier_score_loss
rng = np.random.default_rng(804)
def simulate(n):
    X = rng.normal(size=(2,n))
    p = np.where(X[0]*X[1]<0,.9,.1)
    return X, rng.binomial(1,p)[None,:]
X,y = simulate(600)
T,t = simulate(300)
W = rng.normal(0,.6,(8,2)); b = np.zeros((8,1))
V = rng.normal(0,.6,(1,8)); c = np.zeros((1,1))
def forward(X):
    H = np.tanh(W@X+b)
    z = V@H+c
    return H,z,expit(z)
def loss():
    _,z,_ = forward(X)
    return np.mean(np.logaddexp(0,z)-y*z)
def grads():
    H,z,p = forward(X)
    d = (p-y)/X.shape[1]
    e = (V.T@d)*(1-H*H)
    return e@X.T,e.sum(1,keepdims=True),d@H.T,d.sum(1,keepdims=True)
g = grads()[0][0,0]; eps=1e-5
old=W[0,0]; W[0,0]=old+eps; hi=loss()
W[0,0]=old-eps; lo=loss(); W[0,0]=old
assert abs(g-(hi-lo)/(2*eps))<1e-7
for epoch in range(2500):
    dw,db,dv,dc=grads()
    W-=.15*dw; b-=.15*db; V-=.15*dv; c-=.15*dc
p=forward(T)[2].ravel()
base=LogisticRegression().fit(X.T,y.ravel()).predict_proba(T.T)[:,1]
for name,q in [('network',p),('linear',base)]:
    print(name,roc_auc_score(t.ravel(),q),brier_score_loss(t.ravel(),q))
