rmse <- function(y,p) {
  stopifnot(length(y)==length(p),length(y)>0,
            all(is.finite(y)),all(is.finite(p)))
  sqrt(mean((y-p)^2))
}
rmse(c(2,4),c(1,5))
# 1
set.seed(101)
rnorm(5)
sessionInfo()
