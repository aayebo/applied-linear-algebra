X <- cbind(c(1,2,3), c(2,4,6))
s <- svd(X)$d
sum(s > max(dim(X))*max(s)*.Machine$double.eps)
# 1
T <- matrix(c(0,1,-1,0),2)
T %*% c(2,1)
# -1 2
