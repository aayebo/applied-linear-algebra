P <- matrix(c(.9,.1,.2,.8),2)
x <- c(1,0)
history <- matrix(NA_real_,2,11)
history[,1] <- x
for (k in 1:10) history[,k+1] <- P%*%history[,k]
print(history[,3])
print(colSums(history))
print(eigen(P)$values)
