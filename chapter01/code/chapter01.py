from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[1]
x = np.loadtxt(root/'data/profiles.csv', delimiter=',', skiprows=1, usecols=(1,2,3))
ref = np.array([70,120,90]); scale = np.array([10,20,20])
z = (x-ref)/scale
print('Standardized profiles:', z)
print('Reference distances:', np.linalg.norm(z, axis=1))
D = np.linalg.norm(z[:,None,:]-z[None,:,:], axis=2)
U = z/np.linalg.norm(z, axis=1, keepdims=True)
print('Pairwise distances:', D)
print('Cosine similarities:', U@U.T)
v = np.array([2,1]); w = np.array([4,3])
p = (w@v)/(v@v)*v
assert np.isclose((w-p)@v,0)
assert np.allclose(np.linalg.norm(z,axis=1),[1.5,np.sqrt(1.25),np.sqrt(1.25)])
