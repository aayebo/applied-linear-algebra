import numpy as np
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score
from sklearn.metrics import (roc_auc_score, brier_score_loss,
                             roc_curve, precision_recall_curve)
rng = np.random.default_rng(805)
def cohort(n, shift):
    x = rng.normal(size=(n, 5))
    x[:, 1] += .7*x[:, 0]
    x[:, 0] += shift
    eta = x[:, 0] - x[:, 1] + .5*x[:, 2] - shift
    y = rng.binomial(1, 1/(1+np.exp(-eta)))
    x[rng.random(n) < .15, 1] = np.nan
    return x, y
x, y = cohort(400, 0)
z, t = cohort(300, .8)
pipe = make_pipeline(SimpleImputer(), StandardScaler(),
                     LogisticRegression(max_iter=1000))
inner = StratifiedKFold(4, shuffle=True, random_state=8)
outer = StratifiedKFold(5, shuffle=True, random_state=9)
search = GridSearchCV(pipe, {'logisticregression__C':[.01,.1,1,10]},
                      cv=inner, scoring='neg_brier_score')
print('Nested Brier:', -cross_val_score(search,x,y,cv=outer,
      scoring='neg_brier_score').mean())
search.fit(x,y)
p = search.predict_proba(z)[:,1]
print('External AUC, Brier:',roc_auc_score(t,p),brier_score_loss(t,p))
boot = []
for _ in range(500):
    i = rng.integers(len(t),size=len(t))
    if np.unique(t[i]).size == 2:
        boot.append(roc_auc_score(t[i],p[i]))
print('Conditional AUC interval:',np.quantile(boot,[.025,.975]))
assert np.all((p>=0)&(p<=1))
fig,ax=plt.subplots(1,2,figsize=(8,3.3))
fpr,tpr,_=roc_curve(t,p)
pr,re,_=precision_recall_curve(t,p)
ax[0].plot(fpr,tpr,color='#176B70'); ax[0].plot([0,1],[0,1],'--',color='gray')
ax[0].set(xlabel='False-positive rate',ylabel='Sensitivity',title='ROC')
ax[1].plot(re,pr,color='#176B70'); ax[1].axhline(t.mean(),ls='--',color='gray')
ax[1].set(xlabel='Recall',ylabel='Precision',title='Precision-recall')
fig.tight_layout();fig.savefig('figures/validation5.pdf');plt.close(fig)
fig,ax=plt.subplots(figsize=(5,4));ax.plot([0,1],[0,1],'--',color='gray')
for i in np.array_split(np.argsort(p),6):
    ax.scatter(p[i].mean(),t[i].mean(),color='#176B70')
    ax.annotate(str(len(i)),(p[i].mean(),t[i].mean()),xytext=(5,4),textcoords='offset points')
ax.set(xlim=(0,1),ylim=(0,1),xlabel='Mean predicted probability',ylabel='Observed fraction')
fig.tight_layout();fig.savefig('figures/calibration5.pdf')
