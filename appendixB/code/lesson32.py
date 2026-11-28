import numpy as np
a = np.pi/6
Q = np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
assert np.allclose(Q.T@Q,np.eye(2))
print(Q@np.array([2,0]))
