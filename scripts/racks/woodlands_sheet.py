import cv2,numpy as np,os,subprocess
exec(open('cut.py').read().split("H=230")[0])
os.makedirs('fin',exist_ok=True); W,H=620,150
T={'B':(.20,.90),'A':(.11,.97),'Cobalt':(.09,.95),'Jade':(.09,.95),'Orange':(.13,.94),'Olive Green':(.12,.95),'Opalescent':(.11,.96),'Frosted Cornflower Blue':(.12,.97),'Amber Tortoise':(.12,.96),'Classic Tortoise':(.12,.95),'Blonde Tortoise':(.13,.94),
'Clear Green':(.03,.95),'Clear Brown':(.28,.97),'Clear Blue':(.05,1.0),'Clear':(.12,.97)}
def scallop(w,h,n=10):
    Y,X=np.mgrid[0:h*4,0:w*4]/4.; p=w/n; c=(np.floor(X/p)+.5)*p; return cv2.resize((((X-c)/(p/2))**2+((Y-h)/h)**2<=1).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
for n,(src,b) in B.items():
    if src=='s12r': y0,y1=sub[n]; im=s12r[y0:y1]
    else: y0,y1,x0,x1=b; im=(s0 if src=='s0' else I[src])[y0:y1,x0:x1]
    h=im.shape[0]; a,z=T.get(n,(.11,.96)); e=int(h*.19); im=im[int(h*a):int(h*z)]; im=im[:,:im.shape[1]-e]; w=int(im.shape[0]*W/H); im=im[:,max(0,im.shape[1]-w):]
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(float); S=24
    ln=im[3:7].mean(0); K=181 if 'Tortoise' not in n else 61; pad=np.pad(ln,((K,K),(0,0)),'reflect'); med=np.array([np.median(pad[i:i+2*K],0) for i in range(W)]) if 'Tortoise' not in n else np.array([np.median(pad[i+K-45:i+K+45],0) for i in range(W)])
    top=np.repeat(np.minimum(med*(1.08 if n not in('B','A') else 1.25)+4,255)[None],S,0); o=np.vstack([top,im]); m=np.ones(o.shape[:2],np.float32); m[:S]=scallop(W,S)
    o[S:S+3]*=.86; cv2.imwrite(f'fin/{n}.png',np.dstack([o.clip(0,255).astype(np.uint8),(m*255).astype(np.uint8)]))
R='/home/claude/mahjmatchmaker-data/'
css='file://'+R+'assets/fonts/css/mm-39787744.css'
row=lambda L:''.join(f'<div class=r><img src="fin/{n}.png"><b>{n}</b></div>' for n in L)
ok=['Hot Pink','Lavender','Orange','Lime Green','Olive Green','Jade','Turquoise','Spruce','Cobalt','Frosted Cornflower Blue','Opalescent','Clear','Clear Green','Clear Brown','Clear Blue','Classic Tortoise','Amber Tortoise','Blonde Tortoise']
html=f'''<html><head><link rel=stylesheet href="{css}"><style>*{{box-sizing:border-box;margin:0}}body{{width:1600px;height:1900px;background:#fff;color:#1f3a73;font-family:Montserrat,sans-serif;padding:56px 64px}}
h1{{font:400 62px/1.05 Caprasimo;text-align:center}}h1 i{{font-style:italic}}.s{{text-align:center;font-size:27px;font-weight:600;margin:12px 0 34px}}.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 34px}}.r img{{width:100%;display:block;filter:drop-shadow(0 7px 7px rgba(0,0,0,.25))}}.r b{{display:block;text-align:center;font-size:25px;margin-top:10px;font-weight:700}}
.q{{margin-top:40px;border:4px solid #f56c8f;border-radius:28px;padding:30px 36px 32px}}h2{{font:400 42px Caprasimo;text-align:center;margin-bottom:22px}}.q .g{{grid-template-columns:1fr 1fr}}.q b{{font-size:30px}}.q p{{text-align:center;font-size:25px;font-weight:600;margin-top:22px;line-height:1.4}}.lg{{display:block;margin:34px auto 0;width:400px}}</style></head><body>
<h1>Your racks in Find <i>Your</i> Mat-ch™</h1><div class=s>Cropped from the photos on your website</div><div class=g>{row(ok)}</div>
<div class=q><h2>Which colors are these?</h2><div class=g>{''.join(f'<div class=r><img src="fin/{n}.png"><b>{t}</b></div>' for n,t in(('A','A: Violet or Plum?'),('B','B: Navy or Plum?')))}</div>
<p>We matched everything above to your color names. Navy, Plum and Violet are the three<br>we don't want to mix up, and we only found photos of two of them.</p></div>
<img class=lg src="{R}assets/brand/mahjmatchmaker-wordmark-notag.png"></body></html>'''
open('g.html','w').write(html)
js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1900}});await p.goto('file://"+os.path.abspath('g.html')+"');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'Woodlands racks in Find Your Mat-ch.jpg',type:'jpeg',quality:92});await b.close()})()"
NP=subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip(); subprocess.run(['node','-e',js],env={**os.environ,'NODE_PATH':NP})
