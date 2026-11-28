import numpy as np
G = np.array([[2,-1,0],[-1,3,-1],[0,-1,2]],float)
v = np.linalg.solve(G,[3,0,1]); print('Network',v)
x = np.linalg.solve(G,[12,0,0]); e = np.array([0,1,0])
w = np.linalg.solve(G,e); y = x-w*(e@x)/(1+e@w)
assert np.allclose(y,np.linalg.solve(G+np.outer(e,e),[12,0,0]))
print('Transport',x,y)
M = np.vstack([np.repeat(np.eye(4),4,axis=1),np.tile(np.eye(4),(1,4)),np.eye(4).ravel()])
H = np.zeros((4,4)); H[:2,2:]=[[1,-1],[-1,1]]
assert np.allclose(M@H.ravel(),0)
print('Rank',np.linalg.matrix_rank(M))
X = np.full((4,4),2); np.savetxt('image4.csv',X,delimiter=',',fmt='%d')
assert np.allclose(M@X.ravel(),M@(X+H).ravel())
