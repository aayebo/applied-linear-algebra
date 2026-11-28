P <- c(0,0,0); Q <- c(8,0,0)*c(.5,.5,2)
R <- c(0,6,1)*c(.5,.5,2); S <- c(2,2,3)*c(.5,.5,2)
cross <- function(a,b) c(a[2]*b[3]-a[3]*b[2],
 a[3]*b[1]-a[1]*b[3],a[1]*b[2]-a[2]*b[1])
n <- cross(Q-P,R-P); len <- function(x) sqrt(sum(x*x))
result <- c(len(n)/2,sum((S-P)*n)/len(n),abs(sum((S-P)*n))/6)
print(result)
stopifnot(isTRUE(all.equal(result,c(2*sqrt(13),16/sqrt(13),32/3))))
u <- rep(1,4); v <- c(1,-1,1,-1); y <- c(7,3,5,1)
a <- sum(y*u)/sum(u*u); b <- sum(y*v)/sum(v*v)
r <- y-a*u-b*v
print(c(a,b,r)); stopifnot(sum(r*u)==0,sum(r*v)==0)
centers <- rbind(c(0,1),c(2,3))
for (x in list(c(1,1),c(2,2),c(1,2))) {
 print(sqrt(rowSums(sweep(centers,2,x)^2)))
}
