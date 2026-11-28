A <- matrix(c(2,1,1,3),2)
b <- c(10,10)
x <- solve(A,b)
print(x)
# 4 2
sqrt(sum((b-A%*%x)^2))
kappa(A, exact=TRUE)
