A <- matrix(c(4,2,2,3),2)
R <- chol(A)
crossprod(R)
X <- matrix(c(3,0,0,1,0,0),3)
s <- svd(X)
s$d
# sqrt(10), 0
X1 <- s$d[1]*tcrossprod(s$u[,1],s$v[,1])
sum((X-X1)^2)
