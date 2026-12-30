import os
from playwright.sync_api import sync_playwright
A='file:///home/claude/outbox/dz/a/'; O='/home/claude/outbox/dz/r2/'; os.makedirs(O,exist_ok=True)
RB=['e5534b','f28a6a','f5a03d','f4cd4b','b9cf5c','57b06f','2fb0a2','5fb4e6','2f6fc4','7f6bcb','c67cc4','f56c8c']
L=dict(zip(range(8),['e5534b','f2803c','eaae1c','57b06f','2fb0a2','2f6fc4','7f6bcb','ee5f86']))
word=lambda s,o:''.join(f'<span style="color:#{L[o+i]}">{c}</span>' for i,c in enumerate(s))
CSS=f'''@font-face{{font-family:Cap;src:url({A}CaprasimoMM.woff2)}}@font-face{{font-family:PF;src:url({A}playfair-display-latin-700-italic.woff2)}}@font-face{{font-family:Pop;src:url({A}poppins-latin-600-normal.woff2)}}@font-face{{font-family:Bit;src:url({A}bitter-latin-700-normal.woff2)}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:#fff;color:#1f2a44;text-align:center}}.f{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}}
.pf{{font:italic 700 78px/1.1 PF}}.cap{{font:400 100px/1.04 Cap}}.pop{{font:600 34px/1.3 Pop;letter-spacing:.16em;text-transform:uppercase}}'''
def cover(bg,name,sub='Artist'):
    return f'''<img src="{A}{bg}" style="position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover"><div style="position:absolute;left:87px;top:281px;width:906px;height:788px;background:#fff"></div><img src="{A}frame-rainbow2.png" style="position:absolute;left:87px;top:281px;width:906px;height:788px">
<div style="position:absolute;left:87px;top:281px;width:906px;height:788px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:128px 0 78px"><div><p class="pf">meet the</p><p style="font:400 128px/1 Cap;margin-top:4px;white-space:nowrap">{word('Mat',0)} {word('Maker',3)}</p></div><p class="pop" style="font-size:54px">{name}</p><img src="{A}logo-nt.png" style="width:470px"></div>'''
S={}
S['A cover']=cover('bm-isla.jpg','Britt Mills')
S['B cover']=f'''<img src="{A}frame-tall2.png" style="position:absolute;left:50px;top:50px;width:980px;height:1250px"><div class="f" style="padding:112px 0 112px;justify-content:space-between"><div><p class="pf" style="font-size:80px">meet the</p><p style="font:400 134px/1.02 Cap;white-space:nowrap">{word('Mat',0)} {word('Maker',3)}</p></div><img src="{A}bm-isla.jpg" style="width:590px;height:590px;object-fit:cover;box-shadow:0 18px 40px rgba(30,30,60,.2)"><p class="pop" style="font-size:54px">Britt Mills</p><img src="{A}logo-nt.png" style="width:460px"></div>'''
S['2 artist']=f'''<div class="f" style="padding:120px 40px 120px;justify-content:space-between"><img src="{A}bm-rosalie.jpg" style="width:620px;height:620px;box-shadow:0 22px 50px rgba(30,30,60,.22)"><div><p class="cap" style="font-size:98px;white-space:nowrap">She paints it first</p><p style="font:700 46px/1.4 Bit;margin-top:26px">Florals and patterns, all by hand.<br>Then it becomes a mahjong mat.</p></div></div>'''
g=''.join(f'<div><img src="{A}bm-{n.lower()}.jpg" style="width:440px;height:440px;object-fit:cover;display:block;box-shadow:0 12px 28px rgba(30,30,60,.18)"><p class="pop" style="margin-top:18px">{n}</p></div>' for n in('Savannah','Novella','Eden','Reba'))
S['3 mats']=f'''<div class="f" style="padding:60px 0 56px;justify-content:space-between"><p class="cap" style="font-size:86px">Hard to pick just one</p><div style="display:grid;grid-template-columns:440px 440px;gap:34px 50px">{g}</div></div>'''
S['4 match']=f'''<div class="f" style="padding:66px 0 60px;justify-content:space-between"><div><p class="pf" style="font-size:66px">Novella found her tiles</p></div><img src="{A}nov.jpg" style="width:850px;height:1062px;border-radius:20px;box-shadow:0 20px 48px rgba(30,30,60,.24)"></div>'''
rb=','.join(f'#{c} {i*100/12:.2f}% {(i+1)*100/12:.2f}%' for i,c in enumerate(RB))
S['5 end']=f'''<div style="position:absolute;display:flex;top:0;left:0">{''.join(f'<img src="{A}bm-{n}.jpg" style="width:360px;height:360px;object-fit:cover">' for n in('eden','reba','novella'))}</div><div class="f" style="top:360px;padding:70px 0 80px;justify-content:space-between"><div><p class="pf">play matchmaker with</p><p class="cap" style="font-size:112px;margin-top:6px">Britt’s mats</p></div><div style="background:linear-gradient(90deg,{rb}) left bottom/100% 14px no-repeat,#1d4584;color:#fff;border-radius:26px 999px 999px 26px;padding:36px 96px 48px 82px;font:700 58px/1.2 Bit">Comment MATCH</div><p style="font:700 44px/1.4 Bit">Britt Mills discount code: MAHJMATCH</p><img src="{A}logo-nt.png" style="width:600px"></div>'''
S['cover Amanda']=cover('at-lila.jpg','Amanda Toppe')
q=''.join(f'<img src="{A}sa-{n}.jpg" style="width:540px;height:675px;object-fit:cover;display:block">' for n in('petal-party','midnight-garden-club','lucky-hand','oyster-season'))
_c=cover('at-lila.jpg','Soirée All Day'); S['cover Soiree']='<div style="position:absolute;left:0;top:0;width:1080px;display:grid;grid-template-columns:540px 540px">'+q+'</div>'+_c[_c.index('>')+1:]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,h in S.items():
        f=O+n+'.html'; open(f,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}'); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto('file://'+f); g.wait_for_timeout(500); g.screenshot(path=O+n+'.png'); g.close()
