A <- matrix(c(2,1,1,3), 2, byrow=TRUE)
x <- c(4,2)
A %*% x
# 10 10
t(A)
dim(A)
A[,1,drop=FALSE]
crossprod(A)
# rows: 5 5; 5 10
