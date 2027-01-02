import json,os,sys,colorsys,subprocess
from PIL import Image
from playwright.sync_api import sync_playwright
from cards import nm
S=json.load(open('sets.json')); REG=json.load(open('/home/claude/mahjmatchmaker-data/registers/current-assets.json'))['sets']
ORDER=[s for s in 'talulah dandy glitterville spring-love la-fete nantucket solara sierra sunset smith heritage heritage-2-0 sorbet pippa limoncello palm-royale willow malachite jasmine shangri-la seabreeze birdie preppy-soiree gatsby moonlight lola osler luminaire taylor lilac-soiree gemma pearlescent glow-wild lagoon drake amara emerald'.split()]
STY=['push','flip','rows','swipe','columns','deal','wall']
WALL=[k for k in json.load(open('/home/claude/w/still/order.json')) if k!='cypress-forest' and os.path.exists(f'a/c-{k}.jpg')]
def acc(h):
    r,g,b=[int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)]; H,L,s=colorsys.rgb_to_hls(r,g,b); L=min(L,.42); return '#%02x%02x%02x'%tuple(round(x*255) for x in colorsys.hls_to_rgb(H,L,max(s,.35) if s>.08 else s))
NEWSETS=json.load(open('newsets.json'))   # sets launched after the 37 catch-up reels: same template, one line each
def spec(k):
    if k in NEWSETS:
        e=NEWSETS[k]; c=len([f for f in os.listdir('c') if f.startswith(k+'-') and f[len(k)+1:-4].isdigit()]); n=e['n']
        return dict(k=k,name=e['name'],n=n,cnt=str(n) if n<15 else f'{n//5*5}+',n6=c,acc=acc(e['tc']),style=e['style'],first=e['first'],m=json.load(open(f'app/{k}/meta.json')),wall=WALL,albums='51',cta=e.get('cta'),pd=e.get('pd',0),counts=[['2,700+','mats','#e58a1f'],['470+','tile sets','#1f9a8d'],['45+','partner brands','#2f6fc4']])
    n=sum(REG[k]['card_counts'].values()); i=ORDER.index(k); c=len([f for f in os.listdir('c') if f.startswith(k+'-') and f[len(k)+1:-4].isdigit()])
    return dict(k=k,name=nm(k),n=n,cnt=str(n) if n<15 else f'{n//5*5}+',n6=c,acc=acc(S[k]['tc']),style=STY[i%7],first='app' if i%2 else 'album',m=json.load(open(f'app/{k}/meta.json')),wall=WALL,albums='51',**{'drake':dict(wdx=45),'emerald':dict(pd=.1)}.get(k,{}))
def prep(k):
    os.makedirs('c',exist_ok=True)
    if subprocess.call([sys.executable,'/home/claude/mahjmatchmaker-data/scripts/checks/reel_cards_unaltered.py',k,'c']) and k in NEWSETS: sys.exit('STOP: a match card was altered')
    for i,f in enumerate(sorted((f for f in os.listdir('new') if f.startswith(k+'-') and f[len(k)+1:-4].isdigit()),key=lambda f:int(f[len(k)+1:-4]))): Image.open('new/'+f).convert('RGB').resize((1080,1350),Image.LANCZOS).save(f'c/{k}-{i}.jpg',quality=95)
    t=Image.open(f'cv/{k}-cover.jpg').convert('RGB'); t.save(f'c/{k}-tall.jpg',quality=97); t.crop((0,285,1080,1635)).save(f'c/{k}-cover.jpg',quality=96)
def html(k): prep(k); open(f'r-{k}.html','w').write(open('year.html').read().replace('__SPEC__',json.dumps(spec(k))))
def openp(p,k):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e)); g.on('requestfailed',lambda r:print('MISS',r.url[-60:]))
    g.goto('file://'+os.getcwd()+f'/r-{k}.html'); g.evaluate("()=>Promise.all([...document.images].map(i=>i.decode().catch(e=>0)))"); g.evaluate("()=>document.fonts.load('40px C').then(()=>document.fonts.load('40px F')).then(()=>document.fonts.ready)"); g.evaluate('FIT()'); return b,g
if __name__=='__main__':
    k=sys.argv[1]; html(k)
    with sync_playwright() as p:
        b,g=openp(p,k); st=g.evaluate('STARTS'); tot=g.evaluate('TOTAL'); print(k,round(tot,2),st); o=f't/{k}'; os.makedirs(o,exist_ok=True); [os.remove(o+'/'+f) for f in os.listdir(o)]
        ts=[float(x) for x in sys.argv[2:]] or [i*1.0 for i in range(int(tot)+1)]
        for n,t in enumerate(ts): g.evaluate(f'render({t})'); g.screenshot(path=f'{o}/{n:03d}.jpg',type='jpeg',quality=88)
        b.close()
    ims=[Image.open(f'{o}/{n:03d}.jpg').resize((270,480)) for n in range(len(ts))]; c=8; W=Image.new('RGB',(c*276,-(-len(ims)//c)*486),'#888'); [W.paste(im,((i%c)*276,i//c*486)) for i,im in enumerate(ims)]; W.save(f't-{k}.jpg',quality=88)
