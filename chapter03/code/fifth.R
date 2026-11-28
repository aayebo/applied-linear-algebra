design <- function(t) {
  a <- 2*pi*t/24
  cbind(1,cos(a),sin(a))
}
F <- design(c(0,6,12,18))
y <- c(74,67,66,73)
b <- qr.solve(F,y)
print(b)
stopifnot(max(abs(b-c(70,4,-3))) < 1e-10)
a <- 2*pi*(0:3)/4
stopifnot(max(abs(cos(a)-cos(5*a))) < 1e-10)
for(t in list(c(0,6,12,18),c(0,12,0,12),c(0,1,2,3),c(0,8,16,20))) {
  d <- svd(design(t))$d
  print(list(times=t,rank=sum(d>1e-10),singular_values=d))
}
E <- rbind(c(1,0,0),c(1,1,1),c(1,2,4))
C <- cbind(c(10,2,0),c(12,1,1),c(22,3,1))
stopifnot(sum(svd(E%*%C)$d>1e-10)==2)
print(solve(E,c(12,14,18)))
