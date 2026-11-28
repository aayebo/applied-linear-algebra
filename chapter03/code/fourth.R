pairs <- rbind(c(1,1),c(1,2),c(2,2),c(2,3),c(3,3))
design <- function(edges) {
  X <- matrix(0,nrow(edges),6)
  for(k in seq_len(nrow(edges))) {
    X[k,edges[k,1]] <- 1
    X[k,3+edges[k,2]] <- 1
  }
  X
}
X <- design(pairs); Z <- design(pairs[-3,])
print(c(qr(X)$rank,qr(Z)$rank))
stopifnot(qr(X)$rank==5,qr(Z)$rank==4)
Y <- outer(c(10,13,8),c(0,2,4),'+')
b <- Y[pairs]
# Fix first visit effect at zero.
w <- numeric(6); w[-4] <- solve(X[,-4],b)
fit <- outer(w[1:3],w[4:6],'+')
print(fit); stopifnot(max(abs(fit-Y))<1e-10)
G <- cbind(1,diag(3))
stopifnot(qr(G)$rank==3,qr(G[1:2,])$rank==2)
A <- rbind(c(1,0,1),c(0,1,1))
B <- rbind(c(1,1,2),c(0,0,1))
stopifnot(qr(rbind(A,B))$rank==3)
