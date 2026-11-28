A <- matrix(c(2,1,1,2),2)
e <- eigen(A,symmetric=TRUE)
e$values
# 3 1
P <- matrix(c(.9,.1,.2,.8),2)
x <- c(1,0)
for(i in 1:10) x <- drop(P%*%x)
print(x)
# approximately .6761 .3239
