import numpy as np
x = np.array([110., 120., np.nan, 130.])
print(np.nanmean(x))
print(np.isfinite(x).sum())
