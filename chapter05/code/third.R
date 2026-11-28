gs <- function(A, modified=FALSE) {
  p <- ncol(A); Q <- A*0; R <- matrix(0,p,p)
  for(j in seq_len(p)) {
    v <- A[,j]
    if(j>1) for(i in seq_len(j-1)) {
      R[i,j] <- sum(Q[,i]*if(modified) v else A[,j])
      v <- v-R[i,j]*Q[,i]
    }
    R[j,j] <- sqrt(sum(v^2)); Q[,j] <- v/R[j,j]
  }
  list(Q=Q,R=R)
}
A <- rbind(rep(1,3),1e-7*diag(3))
for(m in c(FALSE,TRUE)) {
  f <- gs(A,m)
  print(c(norm(crossprod(f$Q)-diag(3),'F'),
          norm(A-f$Q%*%f$R,'F')))
}
Q <- qr.Q(qr(A,LAPACK=TRUE))
print(norm(crossprod(Q)-diag(3),'F'))
A <- cbind(1:3,1:3); y <- c(2,5,5)
f <- svd(A); keep <- f$d>1e-10
b <- f$v[,keep,drop=FALSE]%*%
     (crossprod(f$u[,keep,drop=FALSE],y)/f$d[keep])
stopifnot(max(abs(b-27/28))<1e-10)
ridge <- qr.solve(rbind(A,sqrt(2)*diag(2)),c(y,0,0))
stopifnot(max(abs(ridge-.9))<1e-10)
D <- diff(diag(3)); z <- solve(diag(3)+crossprod(D),c(2,5,2))
stopifnot(max(abs(z-c(2.75,3.5,2.75)))<1e-10)
print(list(minimum_norm=b,ridge=ridge,smooth=z))
X <- cbind(1,0:4); y <- c(2,4,5,9,8)
f <- qr(X); Q <- qr.Q(f); R <- qr.R(f)
b <- backsolve(R,crossprod(Q,y)); r <- y-X%*%b
h <- rowSums(Q^2); B <- backsolve(R,t(Q))
HC3 <- B%*%diag(as.vector((r/(1-h))^2))%*%t(B)
print(HC3)
for(i in 1:5) {
  bi <- qr.solve(X[-i,],y[-i])
  stopifnot(abs(y[i]-sum(X[i,]*bi)-r[i]/(1-h[i]))<1e-10)
}
print(sum((r/(1-h))^2))
