"""How well does a colour ranking put mats Tiffany herself picked (D.sets[].m) near the top? usage: import"""
import json,numpy as np
D=json.load(open('/tmp/fymbk/D.json')); O=D['order']; OI={k:i for i,k in enumerate(O)}
def ev(crs,label):
    r=[];n=0;fr=[]
    for s,c in zip(D['sets'],crs):
        P=[OI[x[0]] for x in s['m'] if x[0] in OI and not D['mats'][x[0]].get('hid') and not D['mats'][x[0]].get('hol')]
        if len(P)<8 or not c: continue
        pos={i:j for j,i in enumerate(c)}; p=[pos.get(i,9999) for i in P]
        r.append([np.mean([x<40 for x in p]),np.mean([x<100 for x in p]),np.mean([x<300 for x in p])]); n+=1
        fr.append(sum(i in set(P) for i in c[:20]))
    r=np.array(r); print(label,'sets',n,'| of her picks in top40 %.3f top100 %.3f top300 %.3f'%tuple(r.mean(0)),'| her picks among first 20 shown: %.2f'%np.mean(fr)); return fr
if __name__=='__main__':
    rk=json.load(open('/tmp/fymbk/rk.json')); ev(rk['cr'],'LIVE cr'); ev(rk['rank'],'LIVE rank')
    import random; random.seed(1); ev([random.sample(range(len(O)),300) for _ in D['sets']],'random')
