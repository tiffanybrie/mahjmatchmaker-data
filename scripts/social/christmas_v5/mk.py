import json,re,os,sys
from PIL import Image
C=json.load(open('cards.json'))
# posting order 1..12 (1 = Spirit of Christmas photo); style of the card section and which part comes first, no two neighbours alike
import collections
PLAN=json.load(open('plan.json'))
BR='let-s-be-besties lets-be-besties anders-ruff bam-bird-boutique bam-let-s-mahjong bam-lets-mahjong bespoke-mahjong-bespoke-x-corey-paige bespoke-mahjong sunday-mahjong mahjong-register peace-love-mahjong oh-my-mahjong my-fair-mahjong virora-mahjong splash-of-color charleston-mahjong-club luxe-mahjong mahj-squad hip-hip-mahjong maison-mahj britt-mills-design britt-mills tigre-de-tartan mahj-mood bird-and-bamboo let-s-mahj-on mahjong-by-si'.split()
FIX={"clara-s-dream-christmas":"Clara's Dream Christmas","santas-mahjong-mail":"Santa's Mahjong Mail","bam-bird-holiday":"Bam Bird Holiday","holiday-love-red-green":"Holiday Love","holiday-love-mat-red-green-side-a-all-over-hearts":"Holiday Love","evergreen-tartan":"Evergreen & Tartan","evergreen-and-tartan":"Evergreen & Tartan","alpine-ski-lodge-winter":"Alpine Ski Lodge","merry-and-striped":"Merry & Striped","holly-jolly-double-sided-leatherette":"Holly Jolly","santa-s-mahjong-mail":"Santa's Mahjong Mail","tartan-toile-no-l":"Tartan Toile Noël","rackin-rudolph":"Rackin' Rudolph","nutcracker-noel-red-and-green":"Nutcracker Noel","tartan-tweed":"Tartan Tweed","peace-love-holiday":"Peace Love Holiday","letters-to-santa":"Letters to Santa","nutcracker-noel-gold":"Nutcracker Noel","tartan-toile-noel":"Tartan Toile Noël","ski-club-red-sweater":"Ski Club Red Sweater","tartan-tidings":"Tartan Tidings","classic-very-merry-mahj":"Classic Very Merry Mahj"}
SKIP=re.compile('festive-plaid|bam-bird-holiday|vegan-leather|wonderland|cognac|polo-club|clara-s-dream')
def name(s):
    s=re.sub('-mat(-hd)?$','',s)
    for b in BR:
        if s.startswith(b+'-'): s=s[len(b)+1:]; break
    return FIX.get(s) or ' '.join(w.capitalize() for w in s.split('-'))
def spec(k):
    L=C[k]; n=len(L); idx=[i for i in range(n) if not SKIP.search(L[i][1])]; seen=set(); pick=[]
    for i in idx:
        nm=name(L[i][1])
        if nm not in seen: seen.add(nm); pick.append(i)
    if len(pick)<4: pick=list(range(n))
    m=json.load(open(f'app/{k}/meta.json'))
    return dict(k=k,n=n,pick=[[i,name(L[i][1])] for i in pick[:16]],m=m,**PLAN[k])
if __name__=='__main__':
    for k in PLAN: s=spec(k); print(k,s['n'],s['style'],s['first'],[x[1] for x in s['pick'][:8]])
