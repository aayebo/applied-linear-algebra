X <- cbind(c(1,2,3,4,5,6),c(2,1,4,3,6,5))
train <- 1:4
mu <- colMeans(X[train,])
s <- apply(X[train,],2,sd)
Z <- scale(X,center=mu,scale=s)
p <- prcomp(Z[train,],center=FALSE,scale.=FALSE)
Z[5:6,]%*%p$rotation
# held-out PC scores
