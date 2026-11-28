A <- matrix(c(2,1,1,2),2)
stopifnot(isSymmetric(A))
stopifnot(all(eigen(A,symmetric=TRUE)$values>0))
stopifnot(isTRUE(all.equal(crossprod(chol(A)),A)))
# no output means all checks passed
