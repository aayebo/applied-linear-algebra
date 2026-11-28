A <- matrix(c(2, 1, 1, 3), nrow=2, byrow=TRUE)
y <- c(10, 10)
x <- qr.solve(A,y)
e <- y - A %*% x
s <- svd(A)$d
yp <- y; yp[length(y)] <- yp[length(y)] + 0.1
z <- qr.solve(A,yp)
stopifnot(max(abs(crossprod(A,e))) < 1e-8)
print(x); print(e); print(s); print(z)
