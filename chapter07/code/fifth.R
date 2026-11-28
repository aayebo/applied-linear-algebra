set.seed(71)
modeprod <- function(X,M,i) {
  p <- c(i,setdiff(seq_along(dim(X)),i))
  Z <- aperm(X,p); d <- dim(Z)
  Y <- array(M %*% matrix(Z,nrow=d[1]),c(nrow(M),d[-1]))
  aperm(Y,order(p))
}
tucker <- function(X,r) {
  U <- lapply(1:3,function(i) {
    Z <- aperm(X,c(i,setdiff(1:3,i)))
    svd(matrix(Z,nrow=dim(X)[i]),nu=r[i],nv=0)$u
  })
  G <- X
  for(i in 1:3) G <- modeprod(G,t(U[[i]]),i)
  for(i in 1:3) G <- modeprod(G,U[[i]],i)
  G
}
S <- array(0,c(30,12,20))
for(j in 1:2) S <- S+outer(outer(rnorm(30),rnorm(12)),rnorm(20))
X <- S+array(rnorm(length(S),sd=.2),dim(S))
stopifnot(max(abs(tucker(S,rep(2,3))-S))<1e-8)
print(sqrt(sum((tucker(X,rep(2,3))-S)^2)/sum(S^2)))
z <- rnorm(100)
D <- cbind(z+rnorm(100,sd=.3),2*z+rnorm(100,sd=.3))
slopes <- function(D) {
  D <- scale(D,center=TRUE,scale=FALSE)
  v <- svd(D)$v[,2]
  c(sum(D[,1]*D[,2])/sum(D[,1]^2),-v[1]/v[2])
}
print(slopes(D))
A <- matrix(rnorm(24),8,3); a <- rnorm(8)
f <- svd(A); p <- crossprod(f$u,a); h <- a-f$u%*%p
K <- rbind(cbind(diag(f$d),p),c(0,0,0,sqrt(sum(h^2))))
stopifnot(max(abs(svd(K)$d-svd(cbind(A,a))$d))<1e-8)
boot <- replicate(500,slopes(D[sample(100,replace=TRUE),])[2])
print(quantile(boot,c(.025,.975)))
