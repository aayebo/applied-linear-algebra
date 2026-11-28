X <- cbind(c(1,2,3),c(2,4,6),c(1,0,1))
s <- svd(X)$d
tol <- max(dim(X))*max(s)*.Machine$double.eps
print(s)
print(sum(s>tol))
print(X %*% c(2,-1,0))
