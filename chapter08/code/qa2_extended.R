A <- matrix(c(1, 0, 0, 1, 1, 1, -1, 1), nrow=4, byrow=TRUE)
y <- c(2, 1, 3, -1)
x <- qr.solve(A,y)
e <- y - A %*% x
s <- svd(A)$d
yp <- y; yp[length(y)] <- yp[length(y)] + 0.1
z <- qr.solve(A,yp)
stopifnot(max(abs(crossprod(A,e))) < 1e-8)
print(x); print(e); print(s); print(z)
