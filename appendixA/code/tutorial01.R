# Run once if needed: install.packages("ggplot2")
# Run in each session when needed: library(ggplot2)
getwd()
R.version.string
sessionInfo()
x <- 12
mass <- 80
print(x / mass)
stopifnot(abs(x/mass - 0.15) < 1e-12)
