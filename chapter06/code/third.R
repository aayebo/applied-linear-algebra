M <- diag(c(2, 1))
K <- matrix(c(4,-2,-2,3), 2)
L <- t(chol(M))
S <- solve(L, K) %*% solve(t(L))
e <- eigen(S, symmetric=TRUE)
V <- solve(t(L), e$vectors)
stopifnot(max(abs(t(V)%*%M%*%V-diag(2))) < 1e-10)
A <- matrix(c(-1,0,6,-2), 2)
H <- matrix(solve(kronecker(diag(2),t(A)) +
                  kronecker(t(A),diag(2)), -as.vector(diag(2))),2)
stopifnot(max(abs(t(A)%*%H+H%*%A+diag(2))) < 1e-10)
F <- matrix(c(-2,1,1,-2),2)
print(solve(F,c(-3,0)))
G <- matrix(c(-2,1,0,0,-2,1,0,0,-1),3)
for (C in list(matrix(1,1,3),matrix(c(0,0,1),1))) {
  O <- rbind(C,C%*%G,C%*%G%*%G)
  print(qr(O)$rank)
}
print(e$values); print(H)
