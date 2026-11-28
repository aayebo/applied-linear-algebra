t <- c(0,1,2); y <- c(8,4,2)
p <- c(6,0)
for (i in 1:100) {
  f <- p[1]*exp(-p[2]*t)
  J <- cbind(exp(-p[2]*t), -t*f)
  d <- qr.solve(J,y-f)
  if (sqrt(sum(d^2)) < 1e-10) break
  step <- 1
  repeat {
    q <- p+step*d
    if (sum((y-q[1]*exp(-q[2]*t))^2) < sum((y-f)^2)) break
    step <- step/2
    if (step < 1e-10) stop('Step failed')
  }
  p <- q
}
print(p); stopifnot(max(abs(p-c(8,log(2))))<1e-6)
A <- rbind(c(1,1),c(0,1),c(1,0)); y <- c(1,-1,2)
x <- c(sum(A[,1]*y)/sum(A[,1]^2),0)
print(x); print(crossprod(A,A%*%x-y))
print(qr.solve(rbind(c(1,1),c(1,-1)),c(10,0)))
y <- c(10,11,12,30); m <- mean(y)
for(i in 1:200){
  w <- 2/pmax(2,abs(y-m)); new <- weighted.mean(y,w)
  if(abs(new-m)<1e-10) break
  m <- new
}
print(new); stopifnot(abs(new-35/3)<1e-6)
t <- 0:4; X <- cbind(1,t,pmax(t-2,0))
print(qr.solve(X,c(2,4,6,7,8)))
for(t in list(rep(c(0,1),each=3),seq(0,1,length.out=6)))
  print(1/sum((t-mean(t))^2))
