import json,re,os,unicodedata,html
from playwright.sync_api import sync_playwright
R='/home/claude/mahjmatchmaker-data/'; L=R+'assets/brand/partner-logos/card/'
B=json.load(open(R+'config/brand-watch-codes.json'))['brands']; T=json.load(open(R+'config/code-truth.json')); pct=next(v for v in T.values() if isinstance(v,dict) and 'Brewtifully' in v)
SP={'I Love Mahj':'2-week free trial','Maison Mahj':'free shipping on tile sets','Mahjong Register':'10% off, not racks','Soirée All Day':'10% off mahjong','Noli June':'10% off $100+',"Let's Be Besties":'10% off mats','Mahjong by SI':'10% off mats'}
D=[]
for b in B:
    n=b['brand']
    if 'Tigre' in n: continue          # never beside "use code" in a graphic
    m=re.search(r'(\d+)%',b['phrase']); p=pct.get(n) or (int(m.group(1)) if m else None); D.append((n,SP.get(n) or (f'{p}% off' if p else 'save with code')))
key=lambda n:re.sub(r'^the ','',n.lower()); D.sort(key=lambda x:key(x[0])); print(len(D)); [print(a,'|',b) for a,b in D]
slug=lambda n:re.sub(r'[^a-z0-9]+','-',n.lower().replace('é','-').replace("&",' ')).strip('-')
miss=[n for n,_ in D if not os.path.exists(L+slug(n)+'.png')]; print('no logo',miss)
CSS='''@font-face{font-family:C;src:url(a/cap.ttf)}@font-face{font-family:F;src:url(a/pf.ttf)}body{margin:0;width:1080px;height:1350px;background:#fff;position:relative;overflow:hidden}body>*,.a{position:absolute;box-sizing:border-box}.h{left:0;width:1080px;text-align:center;font-family:C;color:#1d4584;white-space:nowrap}'''
def cor():
    o=''
    for i,(x,y) in enumerate([(28,28),(872,28),(28,1142),(872,1142)]): o+=f'<div style="left:{x}px;top:{y}px;width:180px;height:180px;overflow:hidden"><img class=a src="jb2/fret.png" style="left:{-525.6 if i%2 else 0}px;top:{-720 if i>1 else 0}px;width:705.6px;height:900px"></div>'
    return o
os.makedirs('send/codes',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    def shot(h,n):
        open('v.html','w').write('<!doctype html><meta charset=utf8><style>'+CSS+'</style>'+h); g.goto('file:///home/claude/w/y/v.html'); g.wait_for_timeout(700); g.screenshot(path=f'send/codes/all-codes-{n}.jpg',type='jpeg',quality=94)
    cells=''.join(f'<div style="left:{70+(i%5)*190}px;top:{486+(i//5)*82}px;width:180px;height:72px;border:2px solid #e6ebf3;border-radius:14px;background:#fff"><img class=a src="file://{L}{slug(n)}.png" style="left:12px;top:8px;width:152px;height:52px;object-fit:contain"></div>' for i,(n,_) in enumerate(D))
    shot(cor()+'<img src="jb2/logo.png" style="left:330px;top:58px;width:420px">'+f'<div class=h style="top:160px;font-size:50px;line-height:60px">Mahjong discount code</div><div style="left:120px;top:232px;width:840px;height:150px;border-radius:80px;background:#1d4584"></div><div class=h style="top:252px;font-size:98px;line-height:110px;color:#fff;letter-spacing:.02em">MAHJMATCH</div><div class=h style="top:402px;font:italic 46px/60px F">saves at {len(D)} mahjong brands</div>'+cells+'<div class=h style="top:1246px;font:italic 36px/48px F;color:#2f6fc4">Swipe for every brand</div>',1)
    h1=(len(D)+1)//2
    for k,part in enumerate((D[:h1],D[h1:]),2):
        rows=''.join(f'<div style="left:96px;top:{236+i*41.5}px;width:888px;height:41.5px;background:{"#f2f6fb" if i%2==0 else "#fff"};border-radius:8px"><span class=a style="left:18px;top:0;font:700 27px/41px Bitter;color:#1d4584;white-space:nowrap">{html.escape(n)}</span><span class=a style="right:18px;top:0;font:600 27px/41px Bitter;color:#2f6fc4;white-space:nowrap">{s}</span></div>' for i,(n,s) in enumerate(part))
        shot(cor()+'<div class=h style="top:74px;font-size:76px;line-height:86px">MAHJMATCH</div><div class=h style="top:162px;font:italic 38px/50px F;color:#2f6fc4">one code at every brand here</div>'+rows+'<div class=h style="top:1224px;font-size:32px;line-height:44px">mahjmatchmaker.com/mahjong-discount-codes</div>',k)
    b.close()
c=f'💸 Mahjong discount code MAHJMATCH saves you money at {len(D)} mahjong brands, on tiles, mats and racks!\n\nOh My Mahjong discount code, Miss Mahjong discount code, Bam Bird Boutique discount code: it’s MAHJMATCH at every brand below.\n\n'+'\n'.join(f'{n}: {s}' for n,s in D)+'\n\nNew brands join all the time, so the full list lives at the link in our bio (mahjmatchmaker.com).\n\n#MahjongDiscountCode #MahjongTiles #MahjongMats #MahjMatch #Affiliate\n'; open('send/codes/all-codes-caption.txt','w').write(c); print(len(c))
