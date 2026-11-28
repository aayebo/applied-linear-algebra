time <- 0:3
y <- c(8,6,5,3)
X <- cbind(1,time)
b <- qr.solve(X,y)
r <- y-X%*%b
print(b)
print(crossprod(X,r))
print(sum(r^2))
print(coef(lm(y~time)))
