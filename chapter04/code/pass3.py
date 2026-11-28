import numpy as np
u = np.array([1.,1.,0.])/np.sqrt(2)
K = np.array([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]])
R = np.outer(u,u)+K
assert np.allclose(R.T@R,np.eye(3))
print(R@np.array([0,0,1]))
Q = np.array([[1,-1],[1,1]])/np.sqrt(2)
Sigma = Q@np.diag([4,1])@Q.T
print(Sigma)
assert np.allclose(Sigma,[[2.5,1.5],[1.5,2.5]])
n=8
S=np.roll(np.eye(n),1,axis=0)
C=(np.eye(n)+S)/2
F=np.fft.fft(np.eye(n),axis=0)/np.sqrt(n)
assert np.allclose(F@C@F.conj().T,np.diag((1+np.exp(-2j*np.pi*np.arange(n)/n))/2))
print('rank',np.linalg.matrix_rank(C))
def shift(a,r,c):
    out=np.zeros_like(a)
    i,j=np.indices(a.shape)
    ok=(i+r>=0)&(i+r<a.shape[0])&(j+c>=0)&(j+c<a.shape[1])
    out[i[ok]+r,j[ok]+c]=a[i[ok],j[ok]]
    return out
x,y=np.indices((48,48))
fixed=np.exp(-((x-19)**2+(y-17)**2)/25)+.6*np.exp(-((x-30)**2+(y-29)**2)/16)
moving=shift(fixed,3,-4)
err=lambda r,c: np.mean((fixed-shift(moving,r,c))**2)
best=min((err(r,c),r,c) for r in range(-6,7) for c in range(-6,7))
print('before',err(0,0),'best',best)
assert best[1:]==(-3,4)
