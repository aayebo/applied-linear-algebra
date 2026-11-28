u <- c(1,1,0)/sqrt(2)
K <- rbind(c(0,-u[3],u[2]),c(u[3],0,-u[1]),c(-u[2],u[1],0))
R <- tcrossprod(u)+K
stopifnot(max(abs(t(R)%*%R-diag(3)))<1e-10)
print(R%*%c(0,0,1))
Q <- rbind(c(1,-1),c(1,1))/sqrt(2)
print(Q%*%diag(c(4,1))%*%t(Q))
n <- 8
S <- diag(n)[c(n,1:(n-1)),]
C <- (diag(n)+S)/2
F <- outer(0:(n-1),0:(n-1),function(k,j) exp(-2i*pi*k*j/n))/sqrt(n)
stopifnot(max(abs(F%*%C%*%Conj(t(F))-diag((1+exp(-2i*pi*(0:(n-1))/n))/2)))<1e-10)
print(qr(C)$rank)
shift <- function(a,r,c) {
  out <- matrix(0,nrow(a),ncol(a))
  for(i in seq_len(nrow(a))) for(j in seq_len(ncol(a))) {
    if(i+r>=1 && i+r<=nrow(a) && j+c>=1 && j+c<=ncol(a)) out[i+r,j+c] <- a[i,j]
  }
  out
}
x <- row(matrix(0,48,48))-1; y <- col(x)-1
fixed <- exp(-((x-19)^2+(y-17)^2)/25)+.6*exp(-((x-30)^2+(y-29)^2)/16)
moving <- shift(fixed,3,-4)
g <- expand.grid(r=-6:6,c=-6:6)
g$error <- mapply(function(r,c) mean((fixed-shift(moving,r,c))^2),g$r,g$c)
print(mean((fixed-moving)^2)); print(g[which.min(g$error),])
