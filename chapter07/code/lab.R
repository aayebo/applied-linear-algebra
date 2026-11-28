A <- matrix(c(2,1,0,4,3,1,2,2,3),3,byrow=TRUE)
b <- c(4,13,15)
print(solve(A,b))
C <- matrix(c(4,2,2,5),2)
L <- t(chol(C))
stopifnot(isTRUE(all.equal(L %*% t(L),C)))
X <- cbind(1,c(-1,0,1)); y <- c(2,4,5)
print(qr.coef(qr(X),y))
A <- diag(c(1,.1)); b <- c(2,.3)
s <- svd(A); lambda <- .01
x <- s$v %*% (s$d/(s$d^2+lambda)*crossprod(s$u,b))
print(x)
# Sparse direct solve (requires Matrix package)
if (requireNamespace('Matrix',quietly=TRUE)) {
 n <- 100
 D <- Matrix::bandSparse(n,k=c(-1,0,1),
   diagonals=list(rep(-1,n-1),rep(3,n),rep(-1,n-1)))
 x <- solve(D,rep(1,n))
 print(sqrt(sum((D %*% x-1)^2)))
}
