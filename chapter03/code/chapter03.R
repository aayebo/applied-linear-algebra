A <- matrix(c(1,0,1,0,1,1,1,1,2),3,3,byrow=TRUE)
z <- c(-1,-1,1)
print(svd(A)$d)
print(qr(A)$rank)
stopifnot(all(A %*% z == 0), all(t(A) %*% z == 0))
for (t in c(0,1,3)) {
  stopifnot(all(A %*% c(3-t,4-t,t) == c(3,4,7)))
}
group <- c(0,0,1,1)
y <- c(4,6,8,10)
fit <- lm(y ~ group)
print(coef(fit))
stopifnot(isTRUE(all.equal(unname(coef(fit)),c(5,4))))
