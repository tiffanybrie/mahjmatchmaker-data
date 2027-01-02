#!/usr/bin/env python3
"""Our own tile picture, laid out from single cut-out faces (Tiffany Jan 1 2027 11:17pm: a compilation instead of the watermarked photo). Usage: pile.py <out.jpg> <w> <h> <layout: wide|round>"""
import sys, os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; out,W,H,lay=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
C=R+'assets/tiles/faces/sunday-blues/cut/'
L={'wide':[('B',60,40,-18),('B',330,-40,12),('B',640,30,-8),('B',930,-50,16),('B',1210,20,-14),('B',1500,-30,9),('B',1760,60,-20),('B',30,520,14),('B',420,600,-10),('B',820,610,8),('B',1200,590,-16),('B',1600,600,12),('dot-8',20,210,-13),('joker',225,330,7),('wind-north',455,120,-9),('dragon-red',690,300,5),('bam-1',925,110,-6),('dot-1',1160,330,9),('flower',1390,110,-7),('bam-7',1610,310,8),('crak-8',1800,90,-11)],
'round':[('B',60,20,-18),('B',420,-60,14),('B',760,40,-10),('B',20,430,16),('B',800,470,-14),('B',380,800,9),('B',60,790,-20),('B',760,800,18),('dot-1',130,90,-12),('wind-north',420,70,7),('dot-8',690,130,-8),('joker',60,420,9),('dragon-red',360,380,-5),('bam-1',660,440,8),('bam-7',210,720,-9),('crak-8',530,740,11)]}[lay]
BW,BH=(2000,880) if lay=='wide' else (1000,1000); tw=232 if lay=='wide' else 262; th=tw*4/3
def t(k,x,y,r):
    w=tw*.888; side=''.join(f'0 {i}px 0 {"#e9dcb8" if i<11 else "#22304a"},' for i in range(1,24))
    sh=f'box-shadow:{side}0 34px 26px rgba(10,20,40,.42)'
    if k=='B': sh='box-shadow:'+''.join(f'0 {i}px 0 {"#1b2739" if i<12 else "#eadfc0"},' for i in range(1,24))+'0 34px 26px rgba(10,20,40,.42)'
    inner='<i style="position:absolute;inset:0;border-radius:inherit;background:linear-gradient(150deg,#4b607c 0%,#2c3c55 22%,#26344a 60%,#1f2b3e 100%);box-shadow:inset 0 0 0 2px rgba(255,255,255,.07),inset 0 10px 18px rgba(255,255,255,.10)"></i>' if k=='B' else f'<img src="file://{C}{k}.png" style="position:absolute;left:-6.3%;top:0;width:112.6%;height:100%">'
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{th}px;transform:rotate({r}deg);border-radius:{w*.115}px;{sh}"><div style="position:absolute;inset:0;border-radius:inherit;overflow:hidden">{inner}</div></div>'
h=f'<body style="margin:0;width:{BW}px;height:{BH}px;overflow:hidden;position:relative;background:radial-gradient(circle at 40% 30%,#9db9cf,#7f9fba)">'+''.join(t(*a) for a in L)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); s=max(W/BW,H/BH); g=b.new_page(viewport={'width':BW,'height':BH},device_scale_factor=s); open('/tmp/pile.html','w').write(h); g.goto('file:///tmp/pile.html'); g.wait_for_timeout(600); g.screenshot(path=out,type='jpeg',quality=93)
