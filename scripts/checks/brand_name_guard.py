"""Brand-name guard (Tiffany Nov 30 2026): Bird Bam Tiles / Bam Bird Boutique / Bird & Bamboo must never be mixed.
Flags any config row whose brand name and host disagree (e.g. a 'Bam Bird Boutique' item linking birdbamtiles.com).
usage: python3 scripts/checks/brand_name_guard.py [index.html ...]  (prints PASS or the mismatches; exit 1 on any)"""
import json,re,sys
G=json.load(open('config/brand-name-guard.json'))['brands']
host2b={v['host']:k for k,v in G.items()}
bad=[]
def chk(where,brand,text):
    for h,b in host2b.items():
        if h in text and brand in G and brand!=b: bad.append(f'{where}: brand "{brand}" but links {h} ({b})')
for f in ['config/link-routes.json','config/partners-pipeline.json']:
    d=json.load(open(f));items=d['brands'] if isinstance(d,dict) and 'brands' in d else [dict(brand=k,**v) for k,v in d.items() if isinstance(v,dict)]
    for it in items:
        if isinstance(it,dict): chk(f,it.get('brand',''),json.dumps(it).split('"stage"')[0] if f.endswith('pipeline.json') else json.dumps(it))
for p in sys.argv[1:]:
    h=open(p).read();i=(h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=')+8;D=json.JSONDecoder().raw_decode(h[i:])[0]
    for col in ('mats','tiles','racks'):
        for k,o in D.get(col,{}).items(): chk(f'{p} {col} {o.get("n","")}',o.get('bn',''),' '.join(str(o.get(x,'')) for x in ('u','u0','dc'))+' '+k)
print('PASS' if not bad else '\n'.join(bad));sys.exit(1 if bad else 0)
