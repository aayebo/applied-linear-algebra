A <- matrix(c(2,1,0,4,5,1,2,4,4),3,byrow=TRUE)
b <- c(4,17,22)
B <- cbind(b,2*b)
X <- solve(A,B)
print(X)
print(norm(B-A %*% X,'I'))
for(q in c(.1,.2)) {
  M <- matrix(c(1,-q,-.25,1),2,byrow=TRUE)
  z <- solve(M,c(60,20)); print(z)
  stopifnot(abs(.75*z[1]+(1-q)*z[2]-80)<1e-8)
}
for(e in c(.1,.01,.001)) {
  M <- matrix(c(1,1,1,1+e),2,byrow=TRUE)
  z <- solve(M,M %*% c(1,1)+c(0,.001))
  print(c(e,norm(M,'I')*norm(solve(M),'I'),z))
}
