A <- matrix(c(2,1,1,1,3,1,1,1,4),3,3,byrow=TRUE)
b <- c(9,10,11)
x <- solve(A,b)
stopifnot(isTRUE(all.equal(as.numeric(x),c(47,32,27)/17)))
print(x); print(sqrt(sum((A%*%x-b)^2)))
print(solve(A,c(1,0,0)))
D <- diag(c(.001,1)); B <- diag(c(1000,1))
print(c(kappa(B,exact=TRUE),kappa(B%*%D,exact=TRUE)))
for(loss in c(0,.25,1)) {
  T <- diag(2+loss,4)
  for(i in 1:3) { T[i,i+1] <- -1; T[i+1,i] <- -1 }
  rhs <- c(10,0,0,0); u <- solve(T,rhs)
  stopifnot(all(u>=0),max(abs(T%*%u-rhs))<1e-10)
  print(c(loss,u))
}
