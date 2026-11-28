import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
rng = np.random.default_rng(2026)
X = rng.normal(size=(100, 3))
X[:, 1] += X[:, 0]
y = X @ [2., -1., .5] + rng.normal(size=100)
m = make_pipeline(StandardScaler(), Ridge(alpha=1))
m.fit(X[:80], y[:80])
p = m.predict(X[80:])
print(np.sqrt(np.mean((y[80:]-p)**2)))
print(np.sqrt(np.mean((y[80:]-y[:80].mean())**2)))
