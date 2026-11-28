import numpy as np
def distance(a,b):
    a,b = np.asarray(a),np.asarray(b)
    if a.shape != b.shape:
        raise ValueError("Shapes must agree")
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("Inputs must be finite")
    return np.linalg.norm(a-b)
print(distance([1,2],[2,3]))
