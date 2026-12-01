"""FYM 1.25.1: Tiffany's Sanctuary matches (Dec 1 2026 12:46am). Adds [mat,[PLM Oak, B&B Dark Blue]] to her 8 sets' m lists and locks.json sets.m.
Usage: python3 match1251.py <build_dir>"""
import sys, json, os
REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))+'/'
B=sys.argv[1]; P=B+'/index.html'; h=open(P).read()
i=h.index('const D=')+8; D,end=json.JSONDecoder().raw_decode(h[i:]); end+=i
S=json.load(open(REPO+'config/fym-adds-dec01-v1251.json')); MAT=S['mats'][0]['key']; RK=S['matches']['rk']
assert MAT in D['mats'], 'mat missing'
for r in RK: assert r in D['racks'], 'rack missing '+r
# her names -> set index, verified by name + slug (printed for the record)
WANT={'Lola':33,'Birdie':29,'Osler':20,'Moonlight':18,'Sunday':134,'Smith':25,'Heritage 1.0':1,'Heritage 2.0':3}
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
