set.seed(81)
X <- matrix(rnorm(400*4),400,4)
X[,2] <- X[,2]+.8*X[,1]
y <- rbinom(400,1,plogis(-.4+X%*%c(1,-.5,.8,.2)))
Z <- scale(X,center=colMeans(X[1:300,]),
           scale=apply(X[1:300,],2,sd))
s <- svd(Z[1:300,])
print(s$d^2/sum(s$d^2))
fit_predict <- function(Z) {
  A <- cbind(1,Z); T <- A[1:300,]; target <- y[1:300]
  b <- rep(0,ncol(A)); P <- diag(length(b)); P[1,1] <- 0
  for (i in 1:30) {
    p <- as.vector(plogis(T%*%b))
    g <- crossprod(T,p-target)+P%*%b
    H <- crossprod(T,T*(p*(1-p)))+P
    d <- solve(H,g); b <- b-d
    if (sqrt(sum(d^2))<1e-9) break
  }
  p <- as.vector(plogis(A[301:400,]%*%b)); q <- y[301:400]
  n1 <- sum(q); n0 <- length(q)-n1
  auc <- (sum(rank(p)[q==1])-n1*(n1+1)/2)/(n1*n0)
  print(c(Brier=mean((p-q)^2),AUC=auc))
  invisible(p)
}
p <- fit_predict(Z)
fit_predict(Z%*%s$v[,1:2])
