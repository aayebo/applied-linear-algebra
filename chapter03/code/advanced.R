A <- matrix(c(1,0,1,2,0,1,1,-1,1,1,2,1,2,0,2,4,0,2,2,-2),5,byrow=TRUE)
N <- cbind(c(-1,-1,1,0),c(-2,1,0,1))
b <- c(6,3,9,12,6)
stopifnot(sum(svd(A)$d > 1e-10)==2, all(A%*%N==0))
for(x in list(c(6,3,0,0),c(3,3,1,1))) stopifnot(all(A%*%x==b))
X <- rbind(c(1,0,0,0),c(1,1,0,0),c(1,0,1,0),c(1,1,1,1))
stopifnot(qr(X[1:3,])$rank==3)
u <- c(-1,-1,1,1); w <- c(-1,1,-1,1)
for(eps in c(.1,.01,.001)) {
 B <- cbind(u,u+eps*w)
 beta <- qr.solve(B,3*u+.02*w)
 stopifnot(isTRUE(all.equal(as.vector(beta),c(3-.02/eps,.02/eps))))
 print(beta)
}
