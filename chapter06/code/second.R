C <- matrix(c(4,2,2,4),2)
x <- c(1,0)
for (k in 1:15) {
  z <- C %*% x
  x <- z / sqrt(sum(z^2))
}
lam <- drop(t(x) %*% C %*% x)
stopifnot(abs(lam-6)<1e-10)
K <- matrix(c(.8,.3,.4,.7),2)
rho <- function(A) max(Mod(eigen(A)$values))
E <- matrix(c(0,0,1,0),2)
h <- 1e-5
stopifnot(abs((rho(K+h*E)-rho(K-h*E))/(2*h)-3/7)<1e-8)
G <- matrix(c(-.5,.3,.2,.1,-.4,.3,0,0,0),3)
q <- .5; t <- 7
B <- diag(3)+G/q
power <- diag(3); U <- matrix(0,3,3)
for (k in 0:30) {
  U <- U + dpois(k,q*t)*power
  power <- B %*% power
}
stopifnot(max(abs(colSums(U)-1))<1e-10)
F <- solve(-G[1:2,1:2])
print(lam); print(colSums(F)); print(U[,1])
print(rho(K %*% diag(c(.8,1))))
print(rho(K %*% diag(c(1,.8))))
