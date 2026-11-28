# Requires glmnet. Run from the project root.
set.seed(805)
cohort <- function(n, shift) {
  x <- matrix(rnorm(n*5),n,5)
  x[,2] <- x[,2]+.7*x[,1]; x[,1] <- x[,1]+shift
  y <- rbinom(n,1,plogis(x[,1]-x[,2]+.5*x[,3]-shift))
  x[runif(n)<.15,2] <- NA
  list(x=x,y=y)
}
d <- cohort(400,0); e <- cohort(300,.8)
lam <- c(.001,.01,.1,1)
fit <- function(x,y,z,l) {
  mu <- colMeans(x,na.rm=TRUE)
  for(j in seq_len(ncol(x))) {
    x[is.na(x[,j]),j] <- mu[j]
    z[is.na(z[,j]),j] <- mu[j]
  }
  m <- glmnet::glmnet(x,y,family='binomial',alpha=0,
                     lambda=sort(l,decreasing=TRUE))
  predict(m,z,s=l,type='response')
}
folds <- function(n,k) sample(rep(seq_len(k),length.out=n))
tune <- function(x,y) {
  f <- folds(length(y),4); loss <- rep(0,length(lam))
  for(k in 1:4) {
    p <- fit(x[f!=k,],y[f!=k],x[f==k,],lam)
    loss <- loss+colSums((p-y[f==k])^2)
  }
  lam[which.min(loss)]
}
f <- folds(length(d$y),5); pred <- numeric(length(f))
for(k in 1:5) {
  l <- tune(d$x[f!=k,],d$y[f!=k])
  pred[f==k] <- fit(d$x[f!=k,],d$y[f!=k],d$x[f==k,],l)
}
print(mean((pred-d$y)^2))
p <- drop(fit(d$x,d$y,e$x,tune(d$x,d$y)))
auc <- function(y,p) {
  m <- sum(y==1); n <- sum(y==0)
  if(m*n==0) return(NA_real_)
  (sum(rank(p)[y==1])-m*(m+1)/2)/(m*n)
}
print(c(AUC=auc(e$y,p),Brier=mean((p-e$y)^2)))
b <- replicate(500,{
  i <- sample(seq_along(p),replace=TRUE)
  auc(e$y[i],p[i])
})
print(quantile(b,c(.025,.975),na.rm=TRUE))
