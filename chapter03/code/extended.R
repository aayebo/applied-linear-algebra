G <- rbind(c(2,4,6,8),c(1,3,5,7),c(3,7,11,15))
Gc <- sweep(G,1,rowMeans(G))
S <- rbind(c(-1,0,1),c(1,-1,0),c(0,1,-1))
rank_abs <- function(A,tol=1e-10) sum(svd(A)$d > tol)
stopifnot(rank_abs(G)==2,rank_abs(Gc)==1)
stopifnot(all(S %*% rep(1,3)==0),all(t(S) %*% rep(1,3)==0))
for (eps in c(1e-2,1e-4,1e-6)) {
  H <- G; H[3,] <- H[3,]+eps*c(1,-1,-1,1)
  print(c(eps,svd(H)$d,rank_abs(H,1e-3),rank_abs(H,1e-7)))
}
stopifnot(all(S %*% c(2,3,4)==S %*% c(5,6,7)))
