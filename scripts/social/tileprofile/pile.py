#!/usr/bin/env python3
"""Our own tile picture: a straight flat lay of single cut-outs, faces and the REAL tile back, all from photos (Tiffany Jan 2 2027 12:05am: no drawn backs, no scattered layout).
Usage: pile.py <out.jpg> <w> <h> <wide|round|inset|close>. When the green dragon arrives: save cut/dragon-green.png and it takes its slot beside the red one."""
import sys, os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; out,W,H,lay=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
C=R+'assets/tiles/faces/sunday-blues/cut/'; G='dragon-green' if os.path.exists(C+'dragon-green.png') else 'back'
rows={'wide':[['back','bam-1','dragon-red',G,'joker','flower','back'],['back','dot-1','crak-8','bam-7','dot-8','wind-north','back']],
      'round':[['back']*7]*2+[['back','back','dragon-red',G,'joker','back','back'],['back','back','bam-1','flower','wind-north','back','back'],['back','back','dot-1','bam-7','crak-8','back','back']]+[['back']*7]*2,
      'inset':[['back','dragon-red',G,'joker','back'],['back','bam-1','flower','wind-north','back'],['back','dot-1','bam-7','crak-8','back']],   # portrait, for the corner of the match cards
      'close':[['bam-1','dragon-red',G,'joker','flower'],['dot-1','crak-8','bam-7','dot-8','wind-north'],['back']*5]}[lay]
BW,BH,tw,gap={'wide':(2000,880,262,14),'round':(1200,1200,212,14),'inset':(827,994,206,13),'close':(1400,1330,262,15)}[lay]; th=tw*1.5
n=len(rows[0]); gw=n*tw+(n-1)*gap; gh=len(rows)*th+(len(rows)-1)*gap; x0=(BW-gw)/2; y0=(BH-gh)/2
B4=['back','back-2','back-3','back-4']
def t(k,x,y,i,j):   # backs: four pictures taken from three real backs, turned and mirrored so no two neighbours carry the same reflection (Tiffany Jan 2 2027 1:10am)
    tr=''
    if k=='back': q=(i*3+j*5+(i*j)%3); k=B4[(i+2*j)%4]; tr=f"transform:scale({-1 if q%2 else 1},{-1 if (q//2)%2 else 1})"
    return f'<div style="position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{tw}px;height:{th}px;filter:drop-shadow(0 5px 6px rgba(20,30,50,.38))"><img src="file://{C}{k}.png" style="position:absolute;left:-6.25%;top:0;width:112.5%;height:100%;{tr}"></div>'
h=f'<body style="margin:0;width:{BW}px;height:{BH}px;overflow:hidden;position:relative;background:#dfe7ee">'+''.join(t(k,x0+i*(tw+gap),y0+j*(th+gap),i,j) for j,r in enumerate(rows) for i,k in enumerate(r))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); s=max(W/BW,H/BH); g=b.new_page(viewport={'width':BW,'height':BH},device_scale_factor=s); open('/tmp/pile.html','w').write(h); g.goto('file:///tmp/pile.html'); g.wait_for_timeout(600); g.screenshot(path=out,type='jpeg',quality=93)
