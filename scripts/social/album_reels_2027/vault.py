import json
from playwright.sync_api import sync_playwright
V=[('lagoon','Lagoon','Oh My Mahjong'),('deco-lagoon','Deco Lagoon','Bam Bird Boutique'),('gatsby','Gatsby','Oh My Mahjong'),('preppy-soiree','Preppy Soirée','Oh My Mahjong'),('moonlight','Moonlight','Oh My Mahjong'),('osler','Osler','Oh My Mahjong'),('lola','Lola','Oh My Mahjong'),('deco-indigo','Deco Indigo','Bam Bird Boutique')]
CSS='''@font-face{font-family:C;src:url(a/cap.ttf)}@font-face{font-family:F;src:url(a/pf.ttf)}body{margin:0;width:1080px;height:1920px;background:#fff;position:relative;overflow:hidden}body *{position:absolute;box-sizing:border-box}.h{left:0;width:1080px;text-align:center;font-family:C;color:#1d4584;white-space:nowrap}'''
def corners():
    o=''
    for i,(x,y) in enumerate([(34,166),(866,166),(34,1640),(866,1640)]):
        o+=f'<div style="left:{x}px;top:{y}px;width:180px;height:180px;overflow:hidden"><img src="jb2/fret.png" style="left:{-(705.6-180) if i%2 else 0}px;top:{-(900-180) if i>1 else 0}px;width:705.6px;height:900px"></div>'
    return o+'<img src="jb2/logo.png" style="left:270px;top:214px;width:540px">'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920})
    def shot(h,out):
        open('v.html','w').write('<!doctype html><meta charset=utf8><style>'+CSS+'</style>'+h); g.goto('file:///home/claude/w/y/v.html'); g.wait_for_timeout(500); g.screenshot(path=out,type='jpeg',quality=95)
    for n,(k,t,br) in enumerate(V,1):
        src='jb2/v-'+k+'.jpg'
        shot(corners()+f'<div class=h style="top:376px;font-size:104px;line-height:118px">From the vault</div><div class=h style="top:500px;font:italic 50px/64px F;color:#2f6fc4">{t} by {br}</div><div style="left:190px;top:590px;width:700px;height:875px;border-radius:30px;overflow:hidden;box-shadow:0 24px 60px rgba(20,35,70,.4)"><img src="{src}" style="left:0;top:0;width:700px"></div><div class=h style="left:140px;width:800px;top:1660px;height:96px;border-radius:60px;background:#1d4584;color:#fff;font-size:34px;line-height:94px">{br} code MAHJMATCH</div>',f'send/vault/january-blues-vault-{n}-{k}.jpg')
    # highlight cover: everything inside the centre circle Instagram crops to
    SW=['#2b3347','#1d4584','#2f6fc4','#5fb4e6','#8ec9de','#9ac6c8']
    import math
    tl=''.join(f'<div style="left:{540+330*math.sin(a)-62}px;top:{960-330*math.cos(a)-82}px;width:124px;height:164px;border-radius:24px;background:{SW[i%6]};transform:rotate({math.degrees(a)}deg);box-shadow:0 10px 18px rgba(20,35,70,.25)"></div>' for i,a in enumerate(2*math.pi*k/12 for k in range(12)))
    shot(tl+'<div class=h style="top:858px;font-size:100px;line-height:100px">January</div><div class=h style="top:956px;font-size:112px;line-height:112px;color:#2f6fc4">Blues</div>','send/january-blues-highlight-cover.jpg'); b.close()
