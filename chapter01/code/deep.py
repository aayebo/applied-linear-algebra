import numpy as np
P,Q,R,S = np.array([[0,0,0],[8,0,0],[0,6,1],[2,2,3]]) * [.5,.5,2]
n = np.cross(Q-P,R-P)
area = np.linalg.norm(n)/2
distance = (S-P) @ n / np.linalg.norm(n)
volume = abs((S-P) @ n)/6
print('area, signed distance, volume:', area,distance,volume)
assert np.allclose([area,distance,volume],[2*np.sqrt(13),16/np.sqrt(13),32/3])
u=np.ones(4); v=np.array([1,-1,1,-1]); y=np.array([7,3,5,1])
a=y@u/(u@u); b=y@v/(v@v)
r=y-a*u-b*v
print('coefficients and residual:',a,b,r)
assert np.allclose([r@u,r@v],[0,0])
centers=np.array([[0,1],[2,3]])
for x in ([1,1],[2,2],[1,2]):
    d=np.linalg.norm(centers-x,axis=1)
    print(x,d)
