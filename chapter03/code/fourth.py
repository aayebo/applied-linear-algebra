import numpy as np
pairs = [(0,0),(0,1),(1,1),(1,2),(2,2)]
def design(edges):
    X = np.zeros((len(edges),6))
    for k,(i,j) in enumerate(edges):
        X[k,i] = X[k,3+j] = 1
    return X
X = design(pairs)
Z = design([e for e in pairs if e != (1,1)])
print('Connected, disconnected ranks:', np.linalg.matrix_rank(X), np.linalg.matrix_rank(Z))
assert np.linalg.matrix_rank(X)==5 and np.linalg.matrix_rank(Z)==4
Y = np.array([10,13,8])[:,None]+np.array([0,2,4])
b = np.array([Y[i,j] for i,j in pairs])
w = np.linalg.lstsq(X,b,rcond=None)[0]
fit = w[:3,None]+w[3:]
print('Reconstructed scores:\n',fit)
assert np.allclose(fit,Y)
G = np.column_stack((np.ones(3),np.eye(3)))
assert np.linalg.matrix_rank(G)==3 and np.linalg.matrix_rank(G[:2])==2
A = np.array([[1,0,1],[0,1,1]])
B = np.array([[1,1,2],[0,0,1]])
assert np.linalg.matrix_rank(np.vstack((A,B)))==3
