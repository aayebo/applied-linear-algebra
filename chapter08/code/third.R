set.seed(803)
t <- runif(120,0,pi)
X <- rbind(cbind(cos(t),sin(t)),
           cbind(1-cos(t),.5-sin(t))) + matrix(rnorm(480,sd=.07),240,2)
y <- rep(1:2,each=120)
ari <- function(a,b) {
  tab <- table(a,b); A <- sum(choose(tab,2))
  B <- sum(choose(rowSums(tab),2)); C <- sum(choose(colSums(tab),2))
  T <- choose(length(a),2); den <- (B+C)/2-B*C/T
  if(den==0) return(1)
  (A-B*C/T)/den
}
km <- kmeans(X,2,nstart=20)$cluster
W <- exp(-as.matrix(dist(X))^2/(2*.15^2)); diag(W) <- 0
D <- diag(1/sqrt(rowSums(W)))
E <- eigen(diag(nrow(X))-D%*%W%*%D,symmetric=TRUE)
U <- E$vectors[,order(E$values)[1:2]]
U <- U/sqrt(rowSums(U^2))
sp <- kmeans(U,2,nstart=20)$cluster
print(c(kmeans=ari(y,km),spectral=ari(y,sp)))
# Optional packages for mixture and SVM:
if(requireNamespace('mclust',quietly=TRUE)) {
  g <- mclust::Mclust(X,G=2,verbose=FALSE)
  print(ari(y,g$classification))
}
if(requireNamespace('e1071',quietly=TRUE)) {
  tr <- c(sample(1:120,90),sample(121:240,90))
  for(k in c('linear','radial')) {
    m <- e1071::svm(X[tr,],factor(y[tr]),kernel=k,scale=TRUE)
    print(mean(predict(m,X[-tr,])==factor(y[-tr])))
  }
}
