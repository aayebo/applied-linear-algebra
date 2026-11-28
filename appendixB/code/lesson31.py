import numpy as np
b = np.array([10,18])
f = {102:17,101:12}
print(np.array([f[i] for i in [101,102]])-b)
