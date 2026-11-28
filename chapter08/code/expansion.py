import numpy as np
rng = np.random.default_rng(801)
p = 12
C = .6 ** np.abs(np.arange(p)[:,None]-np.arange(p))
X = rng.multivariate_normal(np.zeros(p), C, 10)
S = np.cov(X, rowvar=False)
A = .7*S + .3*np.trace(S)/p*np.eye(p)
assert np.linalg.eigvalsh(A).min() > 0
print('rank, shrunk condition:', np.linalg.matrix_rank(S), np.linalg.cond(A))
V = np.linalg.eigh(A)[1][:,::-1]
assert np.allclose(V.T@V,np.eye(p))
means = np.array([[0,0],[2,0],[0,2]])
covs = [np.eye(2), np.diag([2,.5]), np.diag([.5,2])]
train = [rng.multivariate_normal(m,c,100) for m,c in zip(means,covs)]
test = np.vstack([rng.multivariate_normal(m,c,50) for m,c in zip(means,covs)])
y = np.repeat(np.arange(3),50)
M = [a.mean(0) for a in train]
Cs = [np.cov(a,rowvar=False) for a in train]
def scores(covs):
    return np.column_stack([-.5*np.linalg.slogdet(c)[1]-.5*np.sum((test-m)*np.linalg.solve(c,(test-m).T).T,axis=1) for m,c in zip(M,covs)])
for name,cs in [('LDA',[np.mean(Cs,axis=0)]*3),('QDA',Cs)]:
    print(name, np.mean(scores(cs).argmax(1)==y))
