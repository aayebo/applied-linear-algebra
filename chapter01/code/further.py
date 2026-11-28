import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parents[1]
idx = np.array([[0,0,0],[8,0,0],[0,6,0],[2,2,4]])
a,b,c,d = idx * np.array([.5,.5,2])
normal = np.cross(b-a,c-a)
area = np.linalg.norm(normal)/2
volume = abs(normal @ (d-a))/6
assert np.isclose(volume,16)
print('Area, volume:',area,volume)
t = 2*np.pi*np.arange(8)/8
u,v = np.cos(t),np.sin(t)
y = 10+3*u+4*v+.5*np.cos(2*t)
base = y.mean()
alpha,beta = (u@y)/(u@u),(v@y)/(v@v)
fit = base+alpha*u+beta*v
r = y-fit
assert np.allclose([r.sum(),r@u,r@v],[0,0,0])
assert np.allclose([base,alpha,beta,r@r],[10,3,4,1])
print('Baseline, coefficients, RMS:',base,alpha,beta,np.sqrt(np.mean(r*r)))
fig,ax=plt.subplots(figsize=(6,3.2))
ax.plot(t,y,'o-',label='Observed',color='#176B70')
ax.plot(t,fit,'s--',label='Fitted',color='#B67C25')
ax.plot(t,r,'d:',label='Residual',color='#555555')
ax.set(xlabel='Phase (radians)',ylabel='Signal (arbitrary units)')
ax.legend(frameon=False,ncol=3);fig.tight_layout()
fig.savefig(root/'figures'/'waveform.pdf');plt.close(fig)
fig,ax=plt.subplots(figsize=(5,3.4))
ax.fill([0,4,0],[0,0,3],alpha=.15,color='#176B70')
ax.plot([0,4,0,0],[0,0,3,0],color='#176B70')
for x,y,label in [(0,0,'A'),(4,0,'B'),(0,3,'C'),(1,1,'P')]:
    ax.plot(x,y,'o',color='#123447');ax.annotate(label,(x,y),xytext=(6,6),textcoords='offset points')
ax.set(xlabel='x (cm)',ylabel='y (cm)',xlim=(-.3,4.5),ylim=(-.3,3.5),aspect='equal')
fig.tight_layout();fig.savefig(root/'figures'/'surface.pdf');plt.close(fig)
