import numpy as np
rng = np.random.default_rng(31)
d = np.array([1,3,5])
z = rng.choice(d,(10000,3),replace=True).mean(axis=1)
print(d.mean(),z.std(ddof=1))
