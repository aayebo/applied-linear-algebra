x <- 0:3
y <- c(2,4,5,8)
A <- cbind(1,x)
b <- qr.solve(A,y)
Q <- qr.Q(qr(A))
r <- y - A %*% b
stopifnot(max(abs(crossprod(A,r))) < 1e-10)
print(b)
print(sum(r^2))
print(rowSums(Q^2))
w <- c(1,1,1,0.25)
bw <- qr.solve(A*sqrt(w),y*sqrt(w))
print(bw)
stopifnot(max(abs(crossprod(A,w*(y-A%*%bw)))) < 1e-10)
