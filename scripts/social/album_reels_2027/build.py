import json,subprocess,re,unicodedata
from order import POST; from ids import V,C,H; from mk import nm
D='/home/claude/mahjmatchmaker-data/assets/social/album-reels-2027/'
assert len(V)==len(C)==len(H)==33==len(set(V.values()))==len(set(C))==len(set(H)) and all(len(x)==32 for x in [*V.values(),*C,*H])
R=[]
for i,(k,s,a) in enumerate(POST):
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',D+f'{k}/{k}-reel.mp4']))
    n=nm(k); f=re.sub(r'[^A-Za-z0-9 .-]','',unicodedata.normalize('NFD',n))
    R.append(dict(i=i+1,k=k,n=n,f=f,s=s,a=a,d=round(d),v='/_blob/'+V[k],c='/_blob/'+C[i],h='/_blob/'+H[i],t=open(D+f'{k}/caption.txt').read().strip()))
json.dump(R,open('reels.json','w'),ensure_ascii=False,indent=0)
p=open('page.html').read(); p=p.replace('/*DATA*/[]','/*DATA*/'+json.dumps([{x:r[x] for x in r if x!='h'} for r in R],ensure_ascii=False).replace('<','\\u003c'),1)
import os; os.makedirs('pub',exist_ok=True); open('pub/index.html','w').write(p)
print([(r['i'],r['n'],r['d']) for r in R]); print(max(r['d'] for r in R))
