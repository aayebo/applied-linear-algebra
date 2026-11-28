set.seed(802)
X <- matrix(rnorm(300*8),300,8); X[,2:4] <- X[,2:4]+X[,1]
y <- 2*X[,1]-X[,5]+rnorm(300)
b <- rbinom(300,1,plogis(-.5+X[,1]-X[,5]))
sc <- function(A,B) {
 m <- colMeans(A); s <- apply(A,2,sd)
 list(A=scale(A,m,s),B=scale(B,m,s))
}
enet <- function(A,y,l1,l2) {
 c <- rep(0,ncol(A)); z <- y-mean(y)
 for(i in 1:1000) {
  old <- c
  for(j in seq_along(c)) {
   x <- A[,j]; r <- z-A%*%c+x*c[j]; v <- sum(x*r)
   c[j] <- sign(v)*max(abs(v)-l1,0)/(sum(x*x)+l2)
  }
  if(max(abs(c-old))<1e-9) break
 }; c
}
fold <- sample(rep(1:5,each=48)); pen <- c(.1,1,10,30)
err <- sapply(pen,function(l) {
 mean(unlist(lapply(1:5,function(k) {
  v <- which(fold==k); t <- which(fold!=k)
  S <- sc(X[t,],X[v,]); c <- enet(S$A,y[t],l,l)
  (y[v]-mean(y[t])-S$B%*%c)^2
 })))
})
l <- pen[which.min(err)]; S <- sc(X[1:240,],X[241:300,])
c <- enet(S$A,y[1:240],l,l)
w <- crossprod(S$A,y[1:240]-mean(y[1:240])); w <- w/sqrt(sum(w*w))
t <- S$A%*%w; q <- sum(t*(y[1:240]-mean(y[1:240])))/sum(t*t)
print(c(l,sqrt(mean((y[241:300]-mean(y[1:240])-S$B%*%c)^2)),sqrt(mean((y[241:300]-mean(y[1:240])-S$B%*%w*q)^2))))
A <- cbind(1,S$A); B <- cbind(1,S$B); D <- diag(c(0,rep(1,8))); c <- rep(0,9)
for(i in 1:50) {
 p <- plogis(A%*%c); g <- crossprod(A,p-b[1:240])+D%*%c
 step <- solve(crossprod(A,A*as.vector(p*(1-p)))+D,g)
 c <- c-step; if(sqrt(sum(step^2))<1e-9) break
}
p <- as.vector(plogis(B%*%c)); z <- b[241:300]
auc <- mean(outer(p[z==1],p[z==0],'>')+.5*outer(p[z==1],p[z==0],'=='))
print(c(auc,mean((p-z)^2)))
