import sys; sys.path.insert(0,'/tmp/fymbk')
from feat import *
from sklearn.ensemble import HistGradientBoostingClassifier as H
from joblib import Parallel,delayed
rk=json.load(open('/tmp/fymbk/rk.json'))
use=[s for s in S if sum(x[0] in KI for x in s['m'])>=8]
def crf(s):
    v=np.full(len(K),350.); 
    for q,j in enumerate(rk['cr'][S.index(s)]):
        if O[j] in KI: v[KI[O[j]]]=q
    return np.log1p(v)
X0=[feats(s) for s in use]; CR=[crf(s) for s in use]
Y=[np.array([m in {x[0] for x in s['m']} for m in K],int) for s in use]
same=[np.array([M[m].get('bn')==s['maker'] for m in K]) for s in use]
bn=np.array([M[m].get('bn') for m in K])
def met(sc,i,nb):
    P=(Y[i]*(1-hol)).astype(int); 
    if nb: P=P*(~same[i])
    if P.sum()<5: return None
    o=np.argsort(-(sc-99*hol-(99*same[i] if nb else 0))); n=P.sum(); return [P[o[:40]].sum()/n,P[o[:100]].sum()/n,P[o].cumsum()[299]/n,P[o[:20]].sum()]
V={'color only':lambda i:X0[i][:,:-2],'color+old':lambda i:np.column_stack([X0[i][:,:-2],CR[i]]),'color+old+brandflag':lambda i:np.column_stack([X0[i],CR[i]])}
pr=dict(max_iter=100,learning_rate=.06,max_leaf_nodes=10,min_samples_leaf=80,l2_regularization=8,random_state=0)
def wt(idx): return np.concatenate([np.where(Y[i]==1,1/max(1,Y[i].sum()),1/len(K)) for i in idx])*1000
def run(name,f):
    te=[i for i in range(len(use)) if i%6==f]; tr=[i for i in range(len(use)) if i%6!=f]; F=V[name]
    g=H(**pr).fit(np.concatenate([F(i) for i in tr]),np.concatenate([Y[i] for i in tr]),sample_weight=wt(tr)); return [(i,g.decision_function(F(i))) for i in te]
R={}
for name in V:
    r=[x for l in Parallel(2)(delayed(run)(name,f) for f in range(6)) for x in l]
    for nb in(0,1): z=[met(sc,i,nb) for i,sc in r]; z=[a for a in z if a]; print(name,'(other brands only)' if nb else '','top40 %.3f top100 %.3f top300 %.3f first20 %.2f'%tuple(np.mean(z,0)),len(z),flush=True)
for nb in(0,1): z=[met(-CR[i],i,nb) for i in range(len(use))]; z=[a for a in z if a]; print('LIVE','(other brands only)' if nb else '','top40 %.3f top100 %.3f top300 %.3f first20 %.2f'%tuple(np.mean(z,0)))
