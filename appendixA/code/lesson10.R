d <- data.frame(id=1:4, marker=c(2,4,6,8),
                outcome=c(0,0,1,1))
write.csv(d,"synthetic.csv",row.names=FALSE)
d2 <- read.csv("synthetic.csv")
stopifnot(!anyDuplicated(d2$id))
str(d2)
aggregate(marker~outcome,d2,mean)
# group means 3 and 7
