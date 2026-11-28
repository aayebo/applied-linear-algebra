rank <- function(A) sum(svd(A, nu=0, nv=0)$d > 1e-10)
C <- rbind(c(1,2),c(2,1),c(3,3),c(4,5))
R <- rbind(c(1,0,1,2),c(0,1,1,1))
A <- C %*% R
S <- rbind(c(-1,1,0),c(1,-1,0),c(0,0,-1),c(0,0,1))
Sb <- cbind(S,c(0,-1,1,0))
M <- rbind(c(1,1,1,0,0,0),c(0,0,0,1,1,1),
 c(1,0,0,1,0,0),c(0,1,0,0,1,0),c(0,0,1,0,0,1))
N <- rbind(c(1,0),c(0,1),c(-1,-1),c(-1,0),c(0,-1),c(1,1))
D <- diag(6)
stopifnot(all(M %*% N == 0))
values <- sapply(list(A,S,Sb,M,rbind(M,D[c(1,2),]),
 rbind(M,D[c(1,4),])),rank)
print(values)
stopifnot(all(values == c(2,2,3,4,6,5)))
set.seed(3)
X <- matrix(rnorm(24),4,6)
stopifnot(rank(scale(X,center=TRUE,scale=FALSE)) == 3)
