u <- c(1,1)/sqrt(2); v <- c(1,-1)/sqrt(2)
X <- rbind(c(1,1),c(1,-1),c(2,0),c(0,2))
D <- sqrt((X %*% u/2)^2+(X %*% v/.5)^2)
print(sqrt(rowSums(X^2))); print(D)
a <- c(2,8); b <- c(8,2); z <- c(7,5)
w <- b-a
t <- max(0,min(1,sum(w*(z-a))/sum(w*w)))
m <- a+t*w
print(t); print(m); print(z-m)
stopifnot(abs(sum(w*(z-m)))<1e-10)
i <- c(1,2,1,0,3,0); j <- c(1,2,1,1,2,0)
print(sqrt(mean((i-j)^2)))
k <- i+2+c(1,-1,0,0,0,0); d <- k-i
print(mean(d)); print(sum((d-mean(d))^2))
stopifnot(abs(D[2]/D[1]-4)<1e-10)
