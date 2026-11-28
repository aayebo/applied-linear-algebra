n <- 4
A <- 2*diag(n)
A[cbind(1:3,2:4)] <- -1
A[cbind(2:4,1:3)] <- -1
x <- solve(A,c(10,0,0,0))
print(x)
stopifnot(isTRUE(all.equal(x,c(8,6,4,2))))
A <- matrix(c(2,1,1,1,2,0,0,1,2),3,byrow=TRUE)
b <- c(50,40,30)
print(solve(A,b))
print(b-A %*% c(14,13,8))
M <- rbind(kronecker(diag(3),matrix(1,1,3)),
           do.call(cbind,rep(list(diag(3)),3)))
X <- c(2,1,3,1,4,2,3,2,1)
Y <- c(3,0,3,0,5,2,3,2,1)
stopifnot(all(M %*% X == M %*% Y))
print(qr(M)$rank)
