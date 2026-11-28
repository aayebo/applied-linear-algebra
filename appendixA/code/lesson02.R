x <- c(110, 125, NA, 140)
class(x)
is.na(x)
mean(x, na.rm = TRUE)
# 125
sum(x > 120, na.rm = TRUE)
# 2
