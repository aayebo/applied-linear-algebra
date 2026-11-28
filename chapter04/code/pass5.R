A <- rbind(c(.8,.1),c(.2,.9))
S <- rbind(c(1,1),c(1,-1))
stopifnot(isTRUE(all.equal(S %*% A %*% S / 2,
                          rbind(c(1,0),c(-.1,.7)))))
x <- c(100,0)
for (k in 1:20) {
  x <- A %*% x
  stopifnot(abs(sum(x)-100)<1e-9)
}
print(x)
A3 <- rbind(c(.7,.2,.1),c(.2,.7,.2),c(.1,.1,.7))
L <- rbind(c(1,1,0),c(0,0,1))
B <- rbind(c(.9,.3),c(.1,.7))
stopifnot(isTRUE(all.equal(L %*% A3,B %*% L)))
for (eps in c(.1,.01,.001)) {
  M <- rbind(c(1,1),c(1,1+eps))
  err <- solve(M,c(0,.01))
  stopifnot(isTRUE(all.equal(err,c(-.01/eps,.01/eps))))
  print(c(eps,kappa(M,exact=TRUE),err))
}
q <- c(-1,-1,1)
y <- c(2,3,5.3)
z <- y-q*sum(q*y)/sum(q*q)
stopifnot(isTRUE(all.equal(z,c(2.1,3.1,5.2))))
print(z)
