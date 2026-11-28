d <- read.csv("data/biomarkers.csv")
dir.create("figures",showWarnings=FALSE)
pdf("figures/marker_scatter_R.pdf",width=6,height=4)
plot(d$marker,d$pressure,pch=19,col="#176B70",
     xlab="Synthetic marker (units)",
     ylab="Pressure (mmHg)")
abline(lm(pressure~marker,data=d),col="#123447")
dev.off()
