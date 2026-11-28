B <- diag(c(2,3)); C <- matrix(1,2,1); D <- t(C)
f <- c(7,10); g <- 9
S <- 2 - drop(D %*% solve(B,C))
v <- (g-drop(D %*% solve(B,f)))/S
u <- solve(B,f-drop(C)*v)
stopifnot(isTRUE(all.equal(c(u,v),c(18,19,13)/7)))
print(c(u,v))
A <- matrix(c(1,.2,.1,.2,1,.3,.1,.3,1),3,byrow=TRUE)
cfit <- solve(A,c(2.9,4.6,4.1))
print(c(cfit,sum(c(.5,.4,.2)*cfit)))
for (eps in c(.1,.01,.001)) {
  M <- A; M[,3] <- M[,2]+c(0,0,eps)
  b <- drop(M %*% c(2,3,3)); b[3] <- b[3]+.001
  z <- solve(M,b)
  print(c(eps,norm(M,'I')*norm(solve(M),'I'),max(abs(z-c(2,3,3)))))
}
for (q in seq(0,.3,.05)) {
  P <- matrix(c(0,0,q,.2,0,0,0,.3,0),3,byrow=TRUE)
  x <- solve(diag(3)-P,c(40,20,10))
  stopifnot(abs(sum((1-colSums(P))*x)-70)<1e-10)
  print(c(q,x,c(45,30,18)-x))
}
