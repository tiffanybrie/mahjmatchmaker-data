import json,re
from playwright.sync_api import sync_playwright
s=open('reel.html').read(); W=re.search(r"W=(\[[^\]]*\])",s).group(1); W=json.loads(W.replace("'",'"'))
o=[k for k in json.load(open('../still/order.json')) if k!='cypress-forest']
o=o[2:]+o[:1]+['brownstone-bloom']
css=re.search(r'<style>.*?</style>',s,re.S).group(0)
def cov(k,cx,cy,r,a,w): return f'<img src="a/c-{k}.jpg" style="position:absolute;width:{w}px;height:{w*1.25}px;left:{cx-w/2}px;top:{cy-w*.625}px;border-radius:{w*.07}px;box-shadow:0 6px 18px rgba(20,30,70,.28);transform:rotate({a}deg) translateY({-r}px)">'
def disc(cx,cy,R,rot=-15,gap=''):
    g=','.join(f'{c} {i*30}deg {i*30+30}deg' for i,c in enumerate(W)); return f'<div style="position:absolute;left:{cx-R}px;top:{cy-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;background:conic-gradient(from {rot}deg,{g})"></div>'
def ring(ks,cx,cy,r,w,off=0): n=len(ks); return ''.join(cov(k,cx,cy,r,i*360/n+off,w) for i,k in enumerate(ks))
def code(x,y,w,h): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h}px;background:#1d4584;color:#fff;text-align:center"><div style="font:600 {h*.19}px/{h*.24}px Poppins;letter-spacing:{h*.045}px;margin-top:{h*.11}px">DISCOUNT CODE</div><div style="font:{h*.55}px/{h*.6}px C;letter-spacing:2px">MAHJMATCH</div></div>'
def ttl(y,f): return f'<div class="h" style="position:absolute;left:0;width:1080px;text-align:center;top:{y}px;font-size:{f}px;line-height:{f*1.02}px">Our first year<br><span class="r">in matches.</span></div>'
hero=['nantucket','papaya-spritz','tortoise','sunday-tile-set','limoncello','jade','malachite','deco-lagoon','lola','deco-indigo','deco-mulberry','glitterville','brownstone-bloom']
rest=[k for k in o if k not in hero]
def split(rest,n):
    L=len(rest); idx={round(i*L/n)%L for i in range(n)}; return [rest[i] for i in sorted(idx)],[rest[i] for i in range(L) if i not in idx]
soft=['pearlescent','talulah','luminaire','palm-royale','birdie','taylor','year-of-the-goat','heritage-2-0','la-fete','sadie-jane','willow','moonlight','coquette']
mid=[k for k in rest if k not in soft]; import math
# A: whole wheel in frame, icon hub
A=disc(540,745,525)+ring(['nantucket','solara','papaya-spritz','tortoise','pippa','sunday-tile-set','limoncello','jade','malachite','emerald','deco-lagoon','lagoon','lola','deco-indigo','gemma','deco-mulberry','glitterville','brownstone-bloom'],540,745,420,138)+ring(['sunset','sorbet','juniper','seabreeze','osler','lilac-soiree','amara','spring-love'],540,745,250,122,20)+'<div style="position:absolute;left:0;top:0;filter:drop-shadow(0 10px 18px rgba(20,30,70,.35))"><img src="a/icon.png" style="position:absolute;left:340px;top:548px;width:400px;clip-path:inset(17.2% 26.2% 18.6% 26.2% round 26px)"></div>'+ttl(1284,100)+code(190,1500,700,136)
# B: the wheel IS the frame, words in the hub
m=mid[:]; m1,m2=split(m,18); outer=sorted(m2+soft,key=o.index)
B=disc(540,960,1200)+ring(outer,540,960,985,232,4)+ring(m1,540,960,722,208,2)+ring(hero,540,960,482,186)+'<div style="position:absolute;left:180px;top:600px;width:720px;height:720px;border-radius:50%;background:#fff;box-shadow:0 12px 50px rgba(20,30,70,.35)"></div><img src="a/icon.png" style="position:absolute;left:455px;top:640px;width:170px;border-radius:38px">'+ttl(836,86)+code(250,1040,580,122)+'<img src="a/logo.png" style="position:absolute;left:375px;top:1196px;width:330px">'
print(len(outer),len(m1))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920})
    for n,h in (('A',A),('B',B)):
        open('mk.html','w').write('<!doctype html><meta charset=utf8>'+css+f'<body style="margin:0;background:#fff"><div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff">{h}</div>'); g.goto('file:///home/claude/w/reel/mk.html'); g.wait_for_timeout(1500); g.screenshot(path=f'mock-{n}.jpg',type='jpeg',quality=95)
