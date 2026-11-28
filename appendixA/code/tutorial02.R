pressure <- c(110, NA, 130, 140)
print(is.na(pressure))
print(mean(pressure, na.rm=TRUE))
keep <- !is.na(pressure) & pressure >= 125
print(pressure[keep])
print(sum(!is.na(pressure)))
