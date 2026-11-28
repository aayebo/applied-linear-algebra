set.seed(72)
B <- diag(c(2,4)); E <- c(1,2)
w <- solve(B,c(3,6)); z <- solve(B,E)
y <- (8-sum(E*w))/(5-sum(E*z))
stopifnot(isTRUE(all.equal(c(w-z*y,y),rep(1,3))))
L <- rbind(c(2,0,0),c(1,2,0),c(0,1,1))
W <- matrix(rnorm(6000),3); Z <- L %*% W
print(cov(t(forwardsolve(L,Z))))
t <- seq(0,2*pi,length.out=60)
S <- matrix(rnorm(80),40) %*% rbind(sin(t),cos(2*t))
Y <- S + matrix(rnorm(length(S),sd=.5),nrow(S))
a <- svd(Y)
for(k in c(1,2,5,10)) {
  X <- a$u[,1:k,drop=FALSE] %*% diag(a$d[1:k],k,k) %*%
    t(a$v[,1:k,drop=FALSE])
  print(c(k,norm(X-S,'F')/norm(S,'F')))
}
