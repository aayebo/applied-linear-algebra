n <- 100
L <- diag(c(1,rep(2,n-2),1))
for(i in 1:(n-1)) L[i,i+1] <- L[i+1,i] <- -1
D <- diag(exp(seq(0,log(20),length.out=n)))
A <- D %*% (diag(n)+L) %*% D
b <- c(1,rep(0,n-1))
pcg <- function(pre) {
 x <- rep(0,n); r <- b; z <- r/pre; p <- z
 hist <- sqrt(sum(r*r))
 for(k in 1:2000) {
  Ap <- drop(A%*%p); rz <- sum(r*z)
  a <- rz/sum(p*Ap); x <- x+a*p; r <- r-a*Ap
  hist <- c(hist,sqrt(sum(r*r)))
  if(tail(hist,1)<1e-9) break
  z <- r/pre; p <- z+sum(r*z)/rz*p
 }
 stopifnot(sqrt(sum((x-solve(A,b))^2))<1e-7)
 hist
}
print(c(length(pcg(rep(1,n)))-1,length(pcg(diag(A)))-1))
set.seed(7)
X <- matrix(rnorm(480),120,4)%*%matrix(rnorm(240),4,60)+matrix(rnorm(7200,sd=.2),120,60)
Q <- qr.Q(qr(X%*%matrix(rnorm(600),60,10)))
Q <- qr.Q(qr(X%*%crossprod(X,Q)))
s <- svd(crossprod(Q,X))
X4 <- Q%*%s$u[,1:4]%*%diag(s$d[1:4])%*%t(s$v[,1:4])
print(norm(X-X4,'F')/norm(X,'F'))
