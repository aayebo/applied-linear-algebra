X <- matrix(c(1,2,1,3,1,4,1,5),
            ncol=2, byrow=TRUE)
beta <- c(10,2)
print(dim(X))
print(X %*% beta)
print(dim(X[,2,drop=FALSE]))
print(crossprod(X))
