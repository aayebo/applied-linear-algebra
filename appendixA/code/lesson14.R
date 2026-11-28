set.seed(120)
n <- 100
a <- rnorm(n)
b <- .7*a+rnorm(n,sd=.5)
y <- 2+3*a-b+rnorm(n)
X <- cbind(1,a,b)
tr <- 1:75; te <- 76:100
coef <- qr.solve(X[tr,],y[tr])
pred <- drop(X[te,]%*%coef)
sqrt(mean((y[te]-pred)^2))
