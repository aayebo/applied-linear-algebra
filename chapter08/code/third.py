import numpy as np
from sklearn.datasets import make_moons
from sklearn.cluster import KMeans, SpectralClustering
from sklearn.mixture import GaussianMixture
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
X, y = make_moons(n_samples=240, noise=.07, random_state=803)
for name, model in [('k-means', KMeans(2, n_init=20, random_state=8)),
                    ('spectral', SpectralClustering(2, affinity='nearest_neighbors',
                     n_neighbors=12, random_state=8)),
                    ('mixture', GaussianMixture(2, reg_covar=1e-5, random_state=8))]:
    labels = model.fit_predict(X)
    print(name, adjusted_rand_score(y, labels), silhouette_score(X, labels))
A, B, u, v = train_test_split(X, y, test_size=.25, stratify=y, random_state=8)
for kernel in ['linear', 'rbf']:
    model = make_pipeline(StandardScaler(), SVC(kernel=kernel, C=1))
    model.fit(A, u)
    print(kernel, model.score(B, v))
W = np.array([[0,1,0],[1,0,1],[0,1,0]])
L = np.diag(W.sum(axis=1))-W
assert np.allclose(np.linalg.eigvalsh(L), [0,1,3])
