train <- c(2,NA,6); test <- c(NA,100)
m <- mean(train,na.rm=TRUE)
train[is.na(train)] <- m
test[is.na(test)] <- m
print(train); print(test)
