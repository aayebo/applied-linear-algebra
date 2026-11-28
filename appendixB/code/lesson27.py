import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
X = np.array([[1., 2.], [2., 4.], [3., 5.]])
pipe = make_pipeline(StandardScaler(), PCA(1))
pipe.fit(X)
print(pipe.transform([[4., 7.]]).shape)
print(pipe[-1].explained_variance_ratio_)
