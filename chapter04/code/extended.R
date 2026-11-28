Rx <- matrix(c(1,0,0,0,0,-1,0,1,0),3,byrow=TRUE)
Rz <- matrix(c(0,-1,0,1,0,0,0,0,1),3,byrow=TRUE)
v <- c(2,1,0)
a <- Rz %*% Rx %*% v
b <- Rx %*% Rz %*% v
print(a); print(b)
stopifnot(all(a==c(0,2,1)),all(b==c(-1,0,2)))
stopifnot(all(t(Rz)%*%Rz==diag(3)))
print(t(Rz)%*%c(3,4,2))
w <- c(3,1,3,1)/8
intensity <- sum(w*c(20,40,60,80))
stopifnot(intensity==45)
M <- rbind(c(1,1,1,0,0),c(0,1,1,1,0),c(0,0,1,1,1))/3
K <- cbind(c(1,0,-1,1,0),c(0,1,-1,0,1))
stopifnot(qr(M)$rank==3,max(abs(M%*%K))<1e-10)
print(intensity); print(M%*%c(70,73,69,75,73))
