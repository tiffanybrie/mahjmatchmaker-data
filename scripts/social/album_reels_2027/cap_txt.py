import json,re,sys,glob,os
from cards import *
import cards as CC
H=json.load(open('/home/claude/mahjmatchmaker-data/config/social/ig-handles.json')); H=H.get('handles',H)
from mk import spec,ORDER
IG=[]
for f in glob.glob('/tmp/claude-tool-results/*/toolu_01EMcng1X9Nw2QFueQtLHDLn-fcd6f028.txt')+glob.glob('/tmp/claude-tool-results/*/toolu_01Ku4yfq41T3VFLiUdVUuJko-d06855f9.txt'): IG+=json.load(open(f))['posts']
RET={x['slug'].replace('-1-0','') for x in json.load(open('/home/claude/mahjmatchmaker-data/config/tile-retired.json'))['sets'] if x.get('recommend')=='retired'}
def hd(b):
    v=H.get(b); v=v if isinstance(v,str) else (v or {}).get('handle') if v else None
    return '@'+v.lstrip('@') if v else None
def brands(k):
    P=picks(k); L=[S[k]['maker']]+[x['b'] for x in P]
    n=[i for i in range(len(P)) if os.path.exists(f'new/{k}-{i}.png')]; q=json.load(open(f'/tmp/sp-{k}.json'))['cards']
    for i in n:
        for r in q[i]['racks']+q[i]['mat_racks']:
            m=[b for b in H if r.startswith(b)]; L.append(max(m,key=len) if m else r)
    return list(dict.fromkeys(L))
def cap(k):
    p=next((x for x in IG if (x['caption'] or '') and not x['isReel'] and re.search(re.escape(nm(k))+r' Tiles[ :(]',x['caption'])),None); c=p['caption'] if p else ''
    emo=re.match(r'^[^\w\s]+',c); emo=emo[0] if emo else {'lagoon':'🩵','drake':'🦆','amara':'💗','emerald':'💚'}.get(k,'🀄'); he='matched with him' in c; s=spec(k); maker=S[k]['maker']
    P=[x for i,x in enumerate(picks(k)) if os.path.exists(f'new/{k}-{i}.png')][:3]; a=[CC.short(x['n']) for x in P]
    l=f"{emo} {nm(k)} Mahjong Tiles by {maker}\n{maker} discount code MAHJMATCH saves 10%\n\n"
    o,p2=('him','his') if he else ('her','her'); N=nm(k); T=f"{a[0]}, {a[1]} and {a[2]}"; i=ORDER.index(k); c=s['cnt']
    V=[f"We’ve been playing matchmaker! {N} has {c} mat-ches in {p2} album, with rack picks for every date. First up: {T}.",
       f"{N}’s dating pool is {c} mats deep 😉 We’ve been playing matchmaker with the racks, too. First up: {T}.",
       f"{N} is all mat-ched up! We’ve been playing matchmaker, and there are {c} match mock-up cards in {p2} album, with a rack pick for every date. First up: {T}."]
    R=[f"Retired, but never off the market 😉 If {N} lives in your collection, we’ve been playing matchmaker: {c} mats, starting with {T}.",
       f"{N} is from the vault, and still a catch! We’ve been playing matchmaker: if you own {o}, {p2} album has {c} mat-ches with rack picks for every date. First up: {T}.",
       f"ICYMI: {N} may be retired, but {p2} dating pool is {c} mats deep. We’ve been playing matchmaker! First up: {T}."]
    l+='💕 '+(R if k in RET else V)[i%3]
    t=[hd(b) for b in brands(k)]; miss=[b for b in brands(k) if not hd(b)]
    l+="\n\nComment ALBUM and we’ll send you TWO links: our match albums AND Find Your Mat-ch™, where you can match your own tiles, mats and racks!\n\n"+' '.join(dict.fromkeys(x for x in t if x))+"\n#Mahjong #MahjongTiles #MahjongMat #MahjMatch #Affiliate"
    return l,miss,(p or {}).get('permalink')
if __name__=='__main__':
    for k in sys.argv[1:]: print(*cap(k),sep='\n'); print('----')
