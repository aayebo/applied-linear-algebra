import numpy as np
train = np.array([2.,np.nan,6.])
test = np.array([np.nan,100.])
m = np.nanmean(train)
print(np.where(np.isnan(train),m,train))
print(np.where(np.isnan(test),m,test))
