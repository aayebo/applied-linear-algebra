set.seed(7)
A <- matrix(c(2,-1,0,-1,3,-1,0,-1,2),3)
stopifnot(isTRUE(all.equal(sort(eigen(A,symmetric=TRUE)$values),c(1,2,4))))
n <- 40
B <- diag(.6,n)
B[cbind(1:(n-1),2:n)] <- .2
B[cbind(2:n,1:(n-1))] <- .2
forward <- function(x) as.vector(B %*% matrix(x,n) %*% t(B))
adjoint <- function(y) as.vector(t(B) %*% matrix(y,n) %*% B)
u <- rnorm(n*n); v <- rnorm(n*n)
stopifnot(abs(sum(u*forward(v))-sum(adjoint(u)*v))<1e-8)
M <- matrix(rnorm(80*3),80,3) %*% matrix(rnorm(3*20),3,20)
mask <- matrix(runif(length(M))<.75,nrow(M))
Z <- matrix(0,nrow(M),ncol(M))
for (i in 1:150) {
  Y <- Z; Y[mask] <- M[mask]
  s <- svd(Y)
  Z <- s$u %*% diag(pmax(s$d-.4,0)) %*% t(s$v)
}
print(sqrt(mean((Z[!mask]-M[!mask])^2)))
