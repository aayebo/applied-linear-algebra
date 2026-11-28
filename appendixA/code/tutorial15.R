X <- cbind(1,c(0,1,2),c(0,2,4))
y <- c(2,4,6)
print(qr(X)$rank)
Z <- X[,1:2]
b <- qr.solve(Z,y)
print(b)
print(sum((y-Z%*%b)^2))
print(svd(X)$d)
