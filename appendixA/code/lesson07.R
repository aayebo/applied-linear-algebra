u <- c(1,1,1)
y <- c(2,4,9)
p <- u * sum(u*y)/sum(u^2)
# 5 5 5
X <- cbind(1,c(0,1,2))
b <- qr.solve(X,y)
# 1.5 3.5
r <- y-X%*%b
crossprod(X,r)
