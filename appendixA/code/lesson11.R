time <- 0:4
marker <- c(8,5,3,2,1)
pdf("trajectory.pdf",width=6,height=4)
plot(time,marker,type="b",pch=19,
     col="#176B70",xlab="Time (days)",
     ylab="Synthetic marker (units)",
     las=1,bty="l")
dev.off()
