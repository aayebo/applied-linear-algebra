import numpy as np
from numpy.linalg import solve, norm, cond
B=np.diag([2.,3.]); C=np.ones((2,1)); D=C.T
f=np.array([7.,10.]); g=9.
S=2-(D@solve(B,C)).item()
v=(g-(D@solve(B,f)).item())/S
u=solve(B,f-C[:,0]*v)
assert np.allclose([*u,v],[18/7,19/7,13/7])
print('Block solution:',u,v)
A=np.array([[1,.2,.1],[.2,1,.3],[.1,.3,1]])
c=solve(A,[2.9,4.6,4.1])
print('Assay:',c,'fourth prediction:',np.dot([.5,.4,.2],c))
for eps in [.1,.01,.001]:
    M=A.copy(); M[:,2]=M[:,1]+[0,0,eps]
    b=M@np.array([2.,3.,3.]); b[2]+=.001
    z=solve(M,b)
    print(eps,cond(M,np.inf),norm(z-[2,3,3],np.inf))
for q in np.arange(0,.301,.05):
    P=np.array([[0,0,q],[.2,0,0],[0,.3,0]])
    x=solve(np.eye(3)-P,[40,20,10])
    exits=(1-P.sum(axis=0))@x
    assert np.isclose(exits,70)
    print(q,x, np.array([45,30,18])-x)
