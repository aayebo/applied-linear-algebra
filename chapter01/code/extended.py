import numpy as np
for r in [np.array([2,2,2,2]), np.array([0,0,0,6])]:
    print('MAE, RMSE:', np.mean(abs(r)), np.sqrt(np.mean(r*r)))
x = np.array([1,2,3]); y = np.array([4,6,8])
def cosine(x,y):
    return (x @ y)/(np.linalg.norm(x)*np.linalg.norm(y))
print('Raw, centered:', cosine(x,y), cosine(x-x.mean(),y-y.mean()))
v = np.array([1,2,1,0]); y = np.array([3,5,2,-1])
a = (v @ y)/(v @ v)
p = a*v; r = y-p
assert np.isclose(v @ r,0)
assert np.isclose(y@y,p@p+r@r)
print('Amplitude, residual:', a,r)
d = np.array([3,4,2])*np.array([.5,.5,2])
print('Physical distance:', np.linalg.norm(d))
