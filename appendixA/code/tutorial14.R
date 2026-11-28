x <- 1:6
y <- c(4,6,8,10,12,15)
train <- 1:4
test <- 5:6
X <- cbind(1,x)
b <- qr.solve(X[train,],y[train])
p <- X[test,]%*%b
print(b)
print(p)
print(sqrt(mean((y[test]-p)^2)))
