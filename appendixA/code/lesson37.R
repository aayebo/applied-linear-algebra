A <- matrix(c(2,1,1,3),2); b <- c(7,11)
x <- solve(A,b)
stopifnot(max(abs(A %*% x-b))<1e-10)
print(x); print(R.version.string)
