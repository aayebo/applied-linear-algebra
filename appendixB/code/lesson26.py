from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
t = np.arange(4)
y = np.array([8, 6, 5, 3])
fig, ax = plt.subplots(figsize=(5, 3))
ax.scatter(t, y, color="#176B70")
ax.plot(t, 7.9-1.6*t, color="#123447")
ax.set(xlabel="Time (synthetic units)",
       ylabel="Biomarker measurement")
fig.tight_layout()
p = Path(__file__).resolve().parents[1]
fig.savefig(p / "trajectory_expanded.pdf")
plt.close(fig)
print("Figure saved")
