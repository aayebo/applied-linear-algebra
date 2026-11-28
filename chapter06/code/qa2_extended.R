A <- matrix(c(0.8, 0.2, 0.3, 0.7, 0.5, 0.5), nrow=3, byrow=TRUE)
y <- c(0.74, 0.59, 0.65)
x <- qr.solve(A,y)
e <- y - A %*% x
s <- svd(A)$d
yp <- y; yp[length(y)] <- yp[length(y)] + 0.1
z <- qr.solve(A,yp)
stopifnot(max(abs(crossprod(A,e))) < 1e-8)
print(x); print(e); print(s); print(z)
