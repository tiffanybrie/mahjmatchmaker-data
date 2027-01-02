#!/usr/bin/env python3
"""Our own tile picture: a straight flat lay of single cut-outs, faces and the REAL tile back, all from photos (Tiffany Jan 2 2027 12:05am: no drawn backs, no scattered layout).
Usage: pile.py <out.jpg> <w> <h> <wide|round>. When the green dragon arrives: save cut/dragon-green.png and it takes its slot beside the red one."""
import sys, os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; out,W,H,lay=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
C=R+'assets/tiles/faces/sunday-blues/cut/'; G='dragon-green' if os.path.exists(C+'dragon-green.png') else 'back'
rows={'wide':[['back','bam-1','dragon-red',G,'joker','flower','back'],['back','dot-1','crak-8','bam-7','dot-8','wind-north','back']],
      'round':[['back']*5,['back','bam-1','dragon-red',G if G!='back' else 'joker','back'],['back','flower','dot-1','wind-north','back'],['back','bam-7','crak-8' if G=='back' else 'joker','dot-8','back'],['back']*5]}[lay]
BW,BH=(2000,880) if lay=='wide' else (1200,1200); tw=262 if lay=='wide' else 212; th=tw*1.5; gap=14
n=len(rows[0]); gw=n*tw+(n-1)*gap; gh=len(rows)*th+(len(rows)-1)*gap; x0=(BW-gw)/2; y0=(BH-gh)/2
def t(k,x,y,r): return f'<div style="position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{tw}px;height:{th}px;filter:drop-shadow(0 5px 6px rgba(20,30,50,.38))"><img src="file://{C}{k}.png" style="position:absolute;left:-6.25%;top:0;width:112.5%;height:100%;transform:rotate({r}deg)"></div>'
h=f'<body style="margin:0;width:{BW}px;height:{BH}px;overflow:hidden;position:relative;background:#dfe7ee">'+''.join(t(k,x0+i*(tw+gap),y0+j*(th+gap),180 if k=="back" and (i+j)%2 else 0) for j,r in enumerate(rows) for i,k in enumerate(r))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); s=max(W/BW,H/BH); g=b.new_page(viewport={'width':BW,'height':BH},device_scale_factor=s); open('/tmp/pile.html','w').write(h); g.goto('file:///tmp/pile.html'); g.wait_for_timeout(600); g.screenshot(path=out,type='jpeg',quality=93)
