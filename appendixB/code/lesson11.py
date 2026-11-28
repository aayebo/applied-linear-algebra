import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
t = np.arange(4)
y = [8,6,5,3]
plt.scatter(t,y,label="Observations")
plt.plot(t,7.9-1.6*t,label="Fit")
plt.xlabel("Time (synthetic units)")
plt.ylabel("Measurement")
plt.legend()
plt.tight_layout()
plt.savefig("trajectory.png",dpi=200)
plt.close()
