import numpy as np
def distance(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape:
        raise ValueError("Shapes must match")
    return np.linalg.norm(a-b)
assert np.isclose(distance([0,0], [3,4]), 5)
try:
    distance([1], [1,2])
except ValueError as e:
    print(e)
