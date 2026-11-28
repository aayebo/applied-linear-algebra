import numpy as np
u = np.array([1., 1.])/np.sqrt(2)
v = np.array([1., -1.])/np.sqrt(2)
X = np.array([[1,1],[1,-1],[2,0],[0,2]])
D = np.sqrt((X@u/2)**2+(X@v/.5)**2)
print('Euclidean:', np.linalg.norm(X,axis=1))
print('Weighted:', D)
a,b,z = np.array([2,8]),np.array([8,2]),np.array([7,5])
w=b-a
t=np.clip(w@(z-a)/(w@w),0,1)
m=a+t*w
print('Mixture:',t,m,'residual:',z-m)
assert np.isclose(w@(z-m),0)
i=np.array([1,2,1,0,3,0]); j=np.array([1,2,1,1,2,0])
print('Pixel RMSE:',np.sqrt(np.mean((i-j)**2)))
k=i+2+np.array([1,-1,0,0,0,0])
d=k-i
print('Offset:',d.mean(),'centered SSE:',sum((d-d.mean())**2))
assert np.isclose(D[1]/D[0],4)
assert np.isclose(sum((d-d.mean())**2),2)
