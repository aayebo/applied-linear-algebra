A <- matrix(c(1, 1, 1, 1.01, 1, 0.99), nrow=3, byrow=TRUE)
y <- c(2, 2.01, 1.99)
x <- qr.solve(A,y)
e <- y - A %*% x
s <- svd(A)$d
yp <- y; yp[length(y)] <- yp[length(y)] + 0.1
z <- qr.solve(A,yp)
stopifnot(max(abs(crossprod(A,e))) < 1e-8)
print(x); print(e); print(s); print(z)
