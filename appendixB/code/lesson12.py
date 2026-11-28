import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
X = np.array([[1,2],[2,3],[3,5],[4,7.]])
sc = StandardScaler().fit(X[:3])
Z = sc.transform(X[:3])
pca = PCA(n_components=1).fit(Z)
print(pca.explained_variance_ratio_)
print(pca.transform(sc.transform(X[3:])))
