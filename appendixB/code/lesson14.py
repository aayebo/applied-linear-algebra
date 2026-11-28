import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
rng = np.random.default_rng(42)
X = rng.normal(size=(100,3))
X[:,1] += .8*X[:,0]
y = X@np.array([2.,-1.,.5])+rng.normal(size=100)
model = make_pipeline(StandardScaler(),Ridge(alpha=1))
model.fit(X[:80],y[:80])
pred = model.predict(X[80:])
print(np.sqrt(np.mean((y[80:]-pred)**2)))
