X <- diag(c(2,1)); y <- c(4,2)
for (lam in c(0,1,4)) {
 print(solve(crossprod(X)+lam*diag(2),crossprod(X,y)))
}
