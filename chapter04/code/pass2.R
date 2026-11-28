R <- matrix(c(0,-1,0,1,0,0,0,0,1),3,byrow=TRUE)
b <- c(10,20,30)
p <- R %*% c(2,3,4)+b
print(p)
stopifnot(all(abs(p-c(7,22,34))<1e-10))
D <- cbind(c(0,1,0,1),c(0,0,1,1),1)
Y <- cbind(c(0,1,0,1.2),c(0,0,1,1))
B <- qr.solve(D,Y)
E <- Y-D%*%B
print(B); print(E)
stopifnot(all(abs(E[,1]-c(.05,-.05,-.05,.05))<1e-10))
Q <- matrix(c(1,-1,1,1),2,byrow=TRUE)/sqrt(2)
K <- t(Q)%*%diag(c(4,1))%*%Q
print(K)
C <- matrix(c(1,0,0,1,1,0,0,1,1,0,0,1),4,byrow=TRUE)/2
print(C%*%c(2,4,8))
for(n in c(4,5)) {
  M <- (diag(n)+diag(n)[c(n,seq_len(n-1)),])/2
  print(c(n,qr(M)$rank))
}
