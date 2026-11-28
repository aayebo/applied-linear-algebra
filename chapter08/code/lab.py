import numpy as np
from scipy.special import expit
from scipy.stats import rankdata
rng = np.random.default_rng(81)
X = rng.normal(size=(400, 4))
X[:, 1] += .8 * X[:, 0]
y = rng.binomial(1, expit(-.4 + X @ [1, -.5, .8, .2]))
mu, sd = X[:300].mean(0), X[:300].std(0, ddof=1)
Z = (X-mu)/sd
_, s, Vt = np.linalg.svd(Z[:300], full_matrices=False)
print('Variance fractions:', s*s/(s@s))
def fit_predict(Z):
    A = np.column_stack((np.ones(400), Z))
    T = A[:300]; target = y[:300]
    b = np.zeros(A.shape[1]); P = np.eye(len(b)); P[0,0] = 0
    for _ in range(30):
        p = expit(T@b)
        g = T.T@(p-target)+P@b
        H = T.T@(T*(p*(1-p))[:,None])+P
        d = np.linalg.solve(H,g); b -= d
        if np.linalg.norm(d)<1e-9: break
    assert np.linalg.norm(g)<1e-6
    p = expit(A[300:]@b); q = y[300:]
    n1 = q.sum(); n0 = len(q)-n1
    auc = (rankdata(p)[q==1].sum()-n1*(n1+1)/2)/(n1*n0)
    print('Brier, AUC:', np.mean((p-q)**2), auc)
    return p
p = fit_predict(Z)
fit_predict(Z@Vt[:2].T)
assert np.allclose(Vt@Vt.T,np.eye(4))
