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
    from PIL import Image
    HERO=['Miss Mahjong','My Fair Mahjong','Bam Bird Boutique','Bespoke Mahjong','Peace Love Mahjong','Virora Mahjong','Charleston Mahjong Club','Anders Ruff']   # most searched or hardest to rank (docs 39, 84a)
    DD=dict(D); OMM='Oh My Mahjong'; TOT=len(D); REST=[n for n,_ in D if n!=OMM and n not in HERO]
    SRC={n:f'{L}{slug(n)}.png' for n,_ in D}
    def logo(n,cx,cy,W,H,area):      # every logo gets the same AREA, so no shape of logo wins
        w,h=Image.open(SRC[n]).size; k=min((area/(w*h))**.5,W/w,H/h); w,h=w*k,h*k
        return f'<img src="file://{SRC[n]}" style="left:{cx-w/2:.1f}px;top:{cy-h/2:.1f}px;width:{w:.1f}px;height:{h:.1f}px">'
    omm='file://'+SRC[OMM]
    h=cor()+f'<img src="jb2/logo.png" style="left:390px;top:58px;width:300px"><img src="{omm}" style="left:375px;top:160px;width:330px"><div class=h style="top:420px;font-size:65px;line-height:76px">Oh My Mahjong discount code</div><div style="left:250px;top:512px;width:580px;height:104px;border-radius:60px;background:#1d4584"></div><div class=h style="top:524px;font-size:64px;line-height:80px;color:#fff;letter-spacing:.03em">MAHJMATCH</div><div class=h style="top:632px;font:italic 40px/52px F">10% off, and it saves at all of these too</div>'
    for i,n in enumerate(HERO):
        x=78+(i%2)*468; y=712+(i//2)*125; h+=f'<div style="left:{x}px;top:{y}px;width:456px;height:113px;border:2px solid #e6ebf3;border-radius:18px"></div>'+logo(n,x+228,y+56.5,400,97,29000)
    shot(h+f'<div class=h style="top:1228px;font:italic 42px/54px F;color:#2f6fc4">Swipe for all {TOT} brands</div>',1)
    per=12; P=[REST[i:i+per] for i in range(0,len(REST),per)]
    for k,part in enumerate(P,2):
        h=cor()+'<div class=h style="top:66px;font-size:52px;line-height:62px">Mahjong discount code</div><div style="left:330px;top:138px;width:420px;height:78px;border-radius:50px;background:#1d4584"></div><div class=h style="top:146px;font-size:46px;line-height:62px;color:#fff;letter-spacing:.03em">MAHJMATCH</div>'
        for i,n in enumerate(part):
            x=70+(i%3)*318; y=250+(i//3)*240; h+=f'<div style="left:{x}px;top:{y}px;width:304px;height:228px;border:2px solid #e6ebf3;border-radius:20px;background:#fff"><div class=a style="left:0;top:150px;width:300px;text-align:center;font:700 {23 if len(n)>22 else 26}px/32px Bitter;color:#1d4584;white-space:nowrap">{html.escape(n)}</div><div class=a style="left:0;top:182px;width:300px;text-align:center;font:600 22px/30px Bitter;color:#2f6fc4">{DD[n]}</div></div>'+logo(n,x+152,y+80,262,126,20500)
        shot(h+f'<div class=h style="top:1238px;font-size:30px;line-height:42px">{"More brands" if k-1<len(P) else "mahjmatchmaker.com/mahjong-discount-codes"}</div>',k)
    b.close()
ORD=['Oh My Mahjong']+HERO+REST
c=f'💸 Oh My Mahjong discount code: MAHJMATCH saves you 10%! The same code saves at {TOT} mahjong brands, on tiles, mats and racks.\n\n'+'\n'.join(f'{n} discount code: MAHJMATCH, {DD[n]}' for n in ['Oh My Mahjong']+HERO)+'\n\nAlso MAHJMATCH:\n'+'\n'.join(f'{n}: {DD[n]}' for n in REST)+'\n\nNew brands join all the time, so the full list lives at the link in our bio (mahjmatchmaker.com).\n\n#OhMyMahjong #MahjongDiscountCode #MahjongTiles #MahjMatch #Affiliate\n'; open('send/codes/all-codes-caption.txt','w').write(c); print(len(c))
