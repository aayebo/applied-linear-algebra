h <- 10^seq(-16,-2,length.out=100)
ref <- h/(sqrt(1+h)+1)
plot(h,pmax(abs(sqrt(1+h)-1-ref)/ref,1e-17),log='xy',type='l')
A <- matrix(c(3,1,1,2),2); b <- c(5,5); x <- c(.9,2.1)
x <- x+solve(A,b-A%*%x)
stopifnot(max(abs(x-c(1,2)))<1e-12)
n <- 64; I <- diag(n); t <- 0:(n-1)
A <- .5*I+.25*(I[c(n,1:(n-1)),]+I[c(2:n,1),])
D <- I[2:n,]-I[1:(n-1),]
truth <- exp(-((t-24)/9)^2)+.5*exp(-((t-44)/1.5)^2)
set.seed(7); b <- drop(A%*%truth)+rnorm(n,0,.02)
stopifnot(max(abs(A%*%((-1)^t)))<1e-12)
plot(t,truth,type='l'); points(t,b,pch=20)
for (lam in c(.001,.1)) {
  x <- qr.solve(rbind(A,sqrt(lam)*D),c(b,rep(0,n-1)))
  lines(t,x,col=ifelse(lam<.01,'orange','darkcyan'))
  print(sqrt(sum((x-truth)^2)/sum(truth^2)))
}
