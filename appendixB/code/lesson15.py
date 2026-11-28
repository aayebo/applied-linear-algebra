import numpy as np
A = np.diag([3.,1.])
print(A.shape,A.dtype)
print(np.linalg.matrix_rank(A))
print(np.linalg.cond(A))
U,s,Vt = np.linalg.svd(A)
print(np.linalg.norm(A-(U*s)@Vt))
