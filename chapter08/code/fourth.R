set.seed(804)
simulate <- function(n) {
  X <- matrix(rnorm(2*n),2,n)
  p <- ifelse(X[1,]*X[2,]<0,.9,.1)
  list(X=X,y=matrix(rbinom(n,1,p),1,n))
}
a <- simulate(600); test <- simulate(300)
X <- a$X; y <- a$y
W <- matrix(rnorm(16,0,.6),8,2); b <- matrix(0,8,1)
V <- matrix(rnorm(8,0,.6),1,8); c0 <- 0
forward <- function(X) {
  H <- tanh(sweep(W%*%X,1,b[,1],'+'))
  z <- V%*%H+c0
  list(H=H,z=z,p=plogis(z))
}
loss <- function() {
  z <- forward(X)$z
  mean(pmax(z,0)+log1p(exp(-abs(z)))-y*z)
}
grads <- function() {
  f <- forward(X); d <- (f$p-y)/ncol(X)
  e <- (t(V)%*%d)*(1-f$H^2)
  list(W=e%*%t(X),b=matrix(rowSums(e),8,1),
       V=d%*%t(f$H),c=sum(d))
}
g <- grads()$W[1,1]; old <- W[1,1]; eps <- 1e-5
W[1,1] <- old+eps; hi <- loss()
W[1,1] <- old-eps; lo <- loss(); W[1,1] <- old
stopifnot(abs(g-(hi-lo)/(2*eps))<1e-7)
for(epoch in 1:2500) {
  g <- grads(); W <- W-.15*g$W; b <- b-.15*g$b
  V <- V-.15*g$V; c0 <- c0-.15*g$c
}
p <- as.vector(forward(test$X)$p)
train <- data.frame(y=as.vector(y),a=X[1,],b=X[2,])
fit <- glm(y~a+b,data=train,family=binomial())
base <- predict(fit,data.frame(a=test$X[1,],b=test$X[2,]),type='response')
auc <- function(y,p) {
  n1 <- sum(y==1); n0 <- sum(y==0)
  (sum(rank(p)[y==1])-n1*(n1+1)/2)/(n1*n0)
}
for(q in list(network=p,linear=base)) {
  print(c(AUC=auc(as.vector(test$y),q),Brier=mean((test$y-q)^2)))
}
