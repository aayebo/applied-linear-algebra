X <- cbind(1,c(-1,0,1)); Y <- cbind(c(9,12,15),c(5,8,7))
B <- qr.solve(X,Y); E <- Y-X%*%B
stopifnot(max(abs(crossprod(X,E)))<1e-10)
stopifnot(abs(sum(E^2)-8/3)<1e-10)
b <- c(-2,-1,0,0,1,2); g <- rep(0:1,each=3)
X <- cbind(1,b,g); y <- c(96,98,100,97,99,101)
stopifnot(max(abs(qr.solve(X,y)-c(100,2,-3)))<1e-10)
V <- diag(3)+4*matrix(1,3,3)
stopifnot(max(abs(solve(V)-diag(3)+4/13))<1e-10)
t <- 0:4; y <- c(2,4,7,6,8)
B <- cbind(1,t,pmax(t-1,0),pmax(t-2,0)); D <- diag(c(0,0,1,1))
for(lam in c(0,1,100)) {
 S <- B%*%solve(crossprod(B)+lam*D,t(B))
 print(list(lambda=lam,fit=S%*%y,df=sum(diag(S))))
}
A <- matrix(c(1,1,1,1.01),2,2); y <- c(5,5.05); x0 <- c(2.5,2.5)
stopifnot(max(abs(solve(A,y)-c(0,5)))<1e-10)
for(lam in c(.001,.1,1)) {
 x <- solve(crossprod(A)+lam*diag(2),crossprod(A,y)+lam*x0)
 print(list(lambda=lam,x=x,residual=sqrt(sum((A%*%x-y)^2))))
}
