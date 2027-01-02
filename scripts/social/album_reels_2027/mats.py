import sys,json,base64,os; sys.path.insert(0,'/home/claude/w/x'); os.chdir('/home/claude/w/x')
from app0 import *
d=json.load(open('../y/deck.json')); os.makedirs('../y/mats',exist_ok=True); import re
need={}; pick={}
for s,r in d.items():
    order=[k for k,_ in r[1]['m']]; rk=dict((k,v) for k,v in r[1]['m']); M={x['k']:x for x in r[3]}; L=[]
    pick[s]=(order,rk)
with sync_playwright() as p:
    b,g=openapp(p,1)
    allk=sorted({k for s in pick for k in pick[s][0][:40]}); info=g.evaluate("ks=>ks.map(k=>({k,...M[k]}))",allk); I={x['k']:x for x in info}
    out={}
    for s,(o,rk) in pick.items():
        L=[]
        for k in o[:40]:
            x=I[k]
            if not x.get('n') or not x.get('pa') or x.get('nc') or x.get('hol') or re.search('Mahjong Studios|Splash|Sunday Mahjong|Yellow Mountain|Tigre',x.get('bn','')) or re.search('Vegan Leather|Cognac|Caroline in Peacock|Bow and Bloom|Painted Water|Watercolor Blooms|Passion Pink|Origami Berry',x['n']): continue
            L.append(dict(rt=bool(x.get('rt') or 'retired' in x['n'].lower()),k=k,n=x['n'].replace(' (retired)',''),b=x['bn'],f=x['f'],w=x['w'],h=x['h'],rk=rk[k]))
        A=[x for x in L if not x['rt']][:13]; L=A if len(A)>=6 else sorted(A+[x for x in L if x['rt']][:6-len(A)],key=lambda x:o.index(x['k']))
        out[s]=dict(n=len(o),tc=d[s][1]['tc'],maker=d[s][1]['maker'],L=L[:13]); print(s,len(o),[(x['n'],x['b'][:12],x['w']) for x in L[:9]])
        for x in L[:13]: need[x['k']]=x['f']
    json.dump(out,open('../y/sets.json','w'))
    for k,f in need.items():
        fn='../y/mats/'+re.sub('[^a-z0-9]+','-',k.lower())[-90:]+'.png'
        if os.path.exists(fn): continue
        r=g.evaluate("async k=>{const v=await Promise.race([matFull(k),new Promise(o=>setTimeout(()=>o('E timeout'),20000))]);const r=await fetch(v);const b=await r.blob();return await new Promise(o=>{const R=new FileReader();R.onload=()=>o(R.result);R.readAsDataURL(b)})}",k)
        if ',' not in r: print('BAD',k,r[:200]); continue
        import io
        from PIL import Image
        if b'<svg' in base64.b64decode(r.split(',',1)[1])[:200] or '%3Csvg' in r[:200]: print('BAD svg',k); continue
        try: Image.open(io.BytesIO(base64.b64decode(r.split(',',1)[1]))).convert('RGB').save(fn)
        except Exception as e: print('BAD img',k,r[:60])
    print(len(need),len(os.listdir('../y/mats'))); b.close()
