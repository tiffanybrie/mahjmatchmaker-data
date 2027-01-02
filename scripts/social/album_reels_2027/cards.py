import json,re,os,base64,subprocess,sys
R='/home/claude/mahjmatchmaker-data/'; S=json.load(open('sets.json')); F=json.load(open(R+'config/tile-racks-picks.json'))['final_lists']; IX=json.load(open(R+'assets/tiles/album/index.json')); RI=json.load(open(R+'assets/racks/card/index.json'))['racks']
BB={x['name'] for x in json.load(open(R+'work/bbracks.json'))}
TF={re.sub('[^a-z0-9]+','-',re.sub(r' \(retired\)','',k).lower()).strip('-'):v['file'] for k,v in IX.items()}; TF['cypress-forest']=TF['cypress']
NM={'la-fete':'La Fête','heritage-2-0':'Heritage 2.0','shangri-la':'Shangri-La','lilac-soiree':'Lilac Soirée','preppy-soiree':'Preppy Soirée','cypress-forest':'Cypress Forest'}
nm=lambda s:NM.get(s) or ' '.join(w.capitalize() for w in s.split('-'))
def short(n):
    m=re.search('“(.+?)”',n)
    if m: return m[1]
    n=re.split(' – |: ',n)[0]; n=re.sub('^The Bow','Bow',n); n=re.sub(r' Watercolor Floral$','',n); return re.sub(r' Mat$','',n)
from PIL import Image
fn=lambda k:'mats/'+re.sub('[^a-z0-9]+','-',k.lower())[-90:]+'.png'
def picks(s):
    L=[x for x in S[s]['L'] if os.path.exists(fn(x['k']))]; big=[x for x in L if min(Image.open(fn(x['k'])).size)>=860]; return (big if len(big)>=4 else L)[:8]
def spec(s):
    C=[]; t=[r.replace('Mahjong Row & Co. Scalloped Tortoise','Oh My Mahjong Tortoise Shell') if s=='amara' else r for r in (F.get(s) or []) if 'Tigre' not in r] or {'shangri-la':['Oh My Mahjong White Acrylic','Peace Love Mahjong Oak'],'preppy-soiree':['Oh My Mahjong White Acrylic','Peace Love Mahjong Oak']}.get(s)
    for i,x in enumerate(picks(s)):
        bb=['Bird & Bamboo '+r[3:] for r in x['rk'] if r.startswith('bb:') and r[3:] in BB]
        racks=(t or bb)[:3]; mr=[b for b in bb if b not in racks][:2]
        im=Image.open(fn(x['k'])); p=f'/tmp/mm-{s}-{i}.jpg'; im.save(p,quality=95)
        C.append(dict(slug=f'{s}-rc{i}',title=f"{nm(s)} + {short(x['n'])}",col=S[s]['tc'],tile_file=TF[s],racks=racks,mat_racks=mr,mat='data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode(),file=f'{s}-{i}.png',tile_brand=S[s]['maker'],code='10% OFF  USE CODE : MAHJMATCH' if s!='cypress-forest' else 'SAVE WITH CODE : MAHJMATCH'))
    return dict(cards=C,max_racks=3)
if __name__=='__main__':
    for s in (sys.argv[1:] or S):
        if os.path.exists(f'new/{s}-3.png') and not sys.argv[1:]: continue
        q=spec(s); json.dump(q,open(f'/tmp/sp-{s}.json','w')); r=subprocess.run(['python3',R+'scripts/albumcard/gen2.py',f'/tmp/sp-{s}.json','/home/claude/w/y/new'],capture_output=True,text=True); print(s,len(q['cards']),(r.stdout+r.stderr)[-600:])
