import numpy as np
x = np.array([110., np.nan, 130., 140.])
valid = np.isfinite(x)
print(valid)
print(x[valid].mean(), valid.sum())
