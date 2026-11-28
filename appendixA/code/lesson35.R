set.seed(31)
d <- c(1,3,5)
z <- replicate(10000,mean(sample(d,replace=TRUE)))
print(c(mean(d),sd(z)))
