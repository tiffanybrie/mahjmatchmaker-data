"""FYM 1.25.2: Tiffany's Grand Bloom matches (Dec 1 2026 11:49am; retired OMM mat). Adds [mat,[B&B Hot Pink, B&B Turquoise Blue]] to her 8 sets' m lists and locks.json sets.m.
Usage: python3 match1251.py <build_dir>"""
import sys, json, os
REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))+'/'
B=sys.argv[1]; P=B+'/index.html'; h=open(P).read()
i=h.index('const D=')+8; D,end=json.JSONDecoder().raw_decode(h[i:]); end+=i
S=json.load(open(REPO+'config/fym-adds-dec01-v1252.json')); MAT=S['mats'][0]['key']; RK=S['matches']['rk']
assert MAT in D['mats'], 'mat missing'
for r in RK: assert r in D['racks'], 'rack missing '+r
# her names -> set index, verified by name + slug (printed for the record)
WANT={'Lola':33,'Moonlight':18,'La Fete':16,'Amara':0,'Jasmine':15,'Gatsby':2,'Birdie':29,'Sadie Jane':352}
mo=D['mats'][MAT]; mo.update(rt=True,u='',oos=1); mo['u_dead']=''
sets=D['sets']; done=[]
for nm,ix in WANT.items():
    s=sets[ix]; label=f"{ix} {s.get('n') or s.get('name')} / {s.get('b') or s.get('bn')} / {s.get('slug') or s.get('k')}"
    m=s.setdefault('m',[])
    if not any((x[0] if isinstance(x,list) else x)==MAT for x in m): m.append([MAT,RK]); done.append(label)
    else: done.append(label+' (already)')
print('\n'.join(done))
h=h[:i]+json.dumps(D,separators=(',',':'),ensure_ascii=False)+h[end:]
open(P,'w').write(h)
L=REPO+'builder/fym_flags/locks.json'; lk=json.load(open(L)); sm=lk.setdefault('sets',{})
for nm,ix in WANT.items():
    s=sets[ix]; k=s.get('slug') or s.get('k') or s.get('n')
    ent=sm.setdefault(k,{}); mm=ent.setdefault('m',[])
    if not any((x[0] if isinstance(x,list) else x)==MAT for x in mm): mm.append([MAT,RK])
json.dump(lk,open(L,'w'),indent=1,ensure_ascii=False); print('locks updated')
