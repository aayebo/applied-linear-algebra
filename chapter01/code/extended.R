for (r in list(c(2,2,2,2),c(0,0,0,6))) {
  print(c(MAE=mean(abs(r)), RMSE=sqrt(mean(r^2))))
}
x <- c(1,2,3); y <- c(4,6,8)
cosine <- function(x,y) sum(x*y)/sqrt(sum(x^2)*sum(y^2))
print(c(cosine(x,y),cosine(x-mean(x),y-mean(y))))
v <- c(1,2,1,0); y <- c(3,5,2,-1)
a <- sum(v*y)/sum(v^2)
p <- a*v; r <- y-p
stopifnot(abs(sum(v*r))<1e-10)
stopifnot(abs(sum(y^2)-sum(p^2)-sum(r^2))<1e-10)
print(a); print(r)
d <- c(3,4,2)*c(.5,.5,2)
print(sqrt(sum(d^2)))
