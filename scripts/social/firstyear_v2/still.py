import json,math,base64,sys
from playwright.sync_api import sync_playwright
o=json.load(open('order.json')); A='/home/claude/mahjmatchmaker-data/assets/'
u=lambda p,m:f"data:image/{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
cx,cy=540,1140
A1=(['nantucket','papaya-spritz','pippa','jasmine','lagoon','lilac-soiree','glitterville'],505,30)
A2=(['solara','sunset','limoncello','emerald','moonlight','deco-mulberry','spring-love'],790,17.4)
A3=(['smith','tortoise','sorbet','shangri-la','lola','gemma','amara'],1075,12.6)
W=218
def arch(ks,r,st):
    s=''
    for i,k in enumerate(ks):
        t=(i-(len(ks)-1)/2)*st;a=math.radians(t);x=cx+r*math.sin(a);y=cy-r*math.cos(a);h=W*1.25
        s+=f'<img src="{u(o[k],"jpeg")}" style="left:{x-W/2:.1f}px;top:{y-h/2:.1f}px;width:{W}px;height:{h}px;transform:rotate({t:.2f}deg)">'
    return s
row=''.join(f'<img src="{u(o[k],"jpeg")}" style="left:{-10+i*220}px;top:1706px;width:202px;height:252px">' for i,k in enumerate(['talulah','sunday-tile-set','seabreeze','osler','dandy']))
html=f'''<style>@font-face{{font-family:C;src:url({u(A+"fonts/CaprasimoMM.ttf","ttf").replace("image/ttf","font/ttf")})}}
@font-face{{font-family:P;src:url({u(A+"fonts/poppins-latin-600-normal.woff2","w").replace("image/w","font/woff2")})}}
body{{margin:0;width:1080px;height:1920px;background:#fff;position:relative;overflow:hidden}}
body>img{{position:absolute;border-radius:16px;box-shadow:0 8px 22px rgba(25,40,80,.20)}}
.t{{position:absolute;left:0;width:1080px;text-align:center;font-family:C;color:#1d4584;white-space:nowrap}}
.l{{position:absolute;left:50%;transform:translateX(-50%)}}
.p{{position:absolute;left:50%;transform:translateX(-50%);background:#1d4584;color:#fff;border-radius:60px;font:600 40px P;line-height:48px;padding:20px 44px;white-space:nowrap}}</style>
{arch(*A3)}{arch(*A2)}{arch(*A1)}{row}
<div class=l style="top:1008px;width:640px"><img src="{u(A+'social/mat-maker/logo-main-no-tagline.png','png')}" style="width:640px;display:block"></div>
<div class=t style="top:1254px;font-size:120px;line-height:122px">Our first year<br><span style="color:#d6608c">in matches.</span></div>
<div class=p style="top:1532px">Discount code: MAHJMATCH</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(html); g.wait_for_timeout(2500); g.screenshot(path='first-year-still.png'); b.close()
