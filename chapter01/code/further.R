idx <- rbind(c(0,0,0),c(8,0,0),c(0,6,0),c(2,2,4))
p <- sweep(idx,2,c(.5,.5,2),'*')
cross <- function(a,b) c(a[2]*b[3]-a[3]*b[2],
 a[3]*b[1]-a[1]*b[3],a[1]*b[2]-a[2]*b[1])
n <- cross(p[2,]-p[1,],p[3,]-p[1,])
area <- sqrt(sum(n^2))/2
volume <- abs(sum(n*(p[4,]-p[1,])))/6
stopifnot(abs(volume-16)<1e-10)
print(c(area=area,volume=volume))
t <- 2*pi*(0:7)/8
u <- cos(t); v <- sin(t)
y <- 10+3*u+4*v+.5*cos(2*t)
b <- mean(y); a <- sum(u*y)/sum(u*u)
beta <- sum(v*y)/sum(v*v)
fit <- b+a*u+beta*v; r <- y-fit
stopifnot(max(abs(c(sum(r),sum(r*u),sum(r*v))))<1e-10)
stopifnot(max(abs(c(b,a,beta,sum(r*r))-c(10,3,4,1)))<1e-10)
print(c(baseline=b,alpha=a,beta=beta,RMS=sqrt(mean(r*r))))
matplot(t,cbind(y,fit,r),type='b',lty=1:3,pch=1:3,
 xlab='Phase (radians)',ylab='Signal (arbitrary units)')
legend('topright',c('Observed','Fitted','Residual'),col=1:3,lty=1:3,pch=1:3,bty='n')
