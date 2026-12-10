#!/usr/bin/env python3
"""Year of the Goat launch reel, v2 (Dec 10 2026, creative review of v1). v1 was a slide show: every scene was a small picture floating in the
middle of a cream frame (dead space top and bottom), the tile photos were soft upscales, and her 21 match cards flashed by raw.
v2 is built as a moving, full-frame piece from Oh My Mahjong's own 4,000px photos:
  hook (goat jokers + the dovetail joint, macro) -> 52 Pantone colors (pan across the real faces) -> natural dovetailed wood backs ->
  the lavender lacquered chest (her "baggage") + its four drawers -> her own mat with her tiles dropped on it -> the bridge line ->
  ALL 21 of her Oh My Mahjong matches in HER order, each match card dealt onto a stack with the real tiles (faces + wood backs) held under
  it the whole time, the background taking a tint from each mat (the "matches everything" angle shown, not said) ->
  Comment MATCH / two links / code -> the approved animated end card, untouched (set_endcard.py).
Words on screen: her caption, word for word (docs/social/year-of-the-goat-copy.md), plus two short lines taken from her Dec 10 11:52am brief
("natural dovetailed wood backs", "these tiles seem to match everything") and the label "Her Oh My Mahjong matches".
Rules kept: no text above y=260 or below y=1580 (pictures and colour run to the edges instead of shrinking to the middle); match cards
never edge to edge; a real cover (cover.jpg); silent, she adds Glamorous (Fergie ft. Ludacris).
Usage: python3 scripts/social/reels/goat_reel_v2.py [--stills t1,t2,...]   -> assets/social/year-of-the-goat-launch/reel/v2/"""
import os, sys, json, subprocess, tempfile, shutil, html as H
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; OUT = R + f'assets/social/{KEY}-launch/reel/v2/'; os.makedirs(OUT, exist_ok=True)
W = os.environ.get('GOAT_REEL_TMP') or tempfile.mkdtemp(); os.makedirs(W, exist_ok=True)
F = R + 'scripts/social/tileprofile/fonts'; L = R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/'; G = R + 'assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-'
spec = json.load(open(R + f'scripts/albumcard/specs/{KEY}_dec09.json'))['mats']
man = json.load(open(R + f'assets/cards/{KEY}/manifest.json'))['cards']
assert [c['mat'] for c in man] == [m['name'] for m in spec], 'cards not in her order'
OMM = [c for c in man if not c['holiday']][:21]; OSPEC = [m for m in spec if not m.get('holiday')][:21]
assert OMM[0]['mat'] == 'Year of the Goat' and len(OMM) == 21
FPS = 30

# ---------- pictures, cut to the size each scene needs (all from OMM's originals) ----------
def crop(src, box, size, out, q=93):
    p = f'{W}/{out}'
    if not os.path.exists(p): Image.open(src).convert('RGB').crop(box).resize(size, Image.LANCZOS).save(p, quality=q)
    return 'file://' + p
P10 = L + '10-year-of-the-goat-collection-9795751.jpg'
hook = crop(P10, (1250, 500, 3000, 3611), (1296, 2304), 'hook2.jpg')
wood = crop(P10, (1380, 1960, 2880, 3960), (1296, 1728), 'wood.jpg')                    # the dovetail joint, close
K = 3948 / 1946.0
faces = crop(L + '08-Tile_Yoga_a.jpg', (round(270 * K), round(552 * K), round((270 + 9 * 138 + 6) * K), round((552 + 5 * 183 + 6) * K)), (2286, 1690), 'faces.jpg')   # 9 x 5 tiles, 254px a tile
def cover_crop(src, out, w, h, cx=.5, cy=.5, zoom=1.0):
    p = f'{W}/{out}'
    if not os.path.exists(p):
        im = Image.open(src).convert('RGB'); s = max(w / im.width, h / im.height) * zoom; im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x = round((im.width - w) * cx); y = round((im.height - h) * cy); im.crop((x, y, x + w, y + h)).save(p, quality=92)
    return 'file://' + p
drawers = [crop(L + f, (0, 0, 4200, 4200) if False else None, (1180, 1180), f'drawerw{i}.jpg') for i, f in enumerate(['06-year-of-the-goat-collection-9933554.jpg',
    '03-year-of-the-goat-collection-5297923.jpg', '04-year-of-the-goat-collection-5728369.jpg', '05-year-of-the-goat-collection-7963006.jpg'])]   # the four drawers, whole photos
mat = cover_crop(R + 'assets/albums/year-of-the-goat/adds/oh-my-mahjong-year-of-the-goat-mat.jpg', 'mat.jpg', 1400, 2300)
chest = 'file://' + R + f'assets/social/{KEY}-launch/intro/baggage-chest-cutout.png'
FD = R + 'assets/tiles/faces/year-of-the-goat/hires/'; drop = ['joker-goat', 'bam-1-peacock', 'flower-pink-peony', 'dragon-green', 'dot-9']
cards, tints = [], []
for i, (c, m) in enumerate(zip(OMM, OSPEC)):
    p = f'{W}/card{i}.jpg'
    if not os.path.exists(p): Image.open(R + f'assets/cards/{KEY}/' + c['file']).convert('RGB').resize((1000, 1250), Image.LANCZOS).save(p, quality=92)
    cards.append('file://' + p)
    im = Image.open(R + m['img']).convert('RGB')
    if m.get('box'): im = im.crop(tuple(m['box']))
    a = np.asarray(im.resize((60, 60))).reshape(-1, 3).astype(float); a = a[(a.min(1) < 235)] if (a.min(1) < 235).sum() > 200 else a
    sat = a.max(1) - a.min(1); col = a[sat >= np.percentile(sat, 55)].mean(0)                 # the mat's colour, not its white ground
    t = col * .30 + np.array([250, 244, 238]) * .70; tints.append('#%02x%02x%02x' % tuple(int(v) for v in t))
# the tiles held under the match cards: a strip of the real faces over a strip of the real wood backs
def band():
    p = f'{W}/band.jpg'
    if not os.path.exists(p):
        fa = Image.open(G + 'faces-5x5@2x.jpg').convert('RGB'); ba = Image.open(G + 'backs-5x5@2x.jpg').convert('RGB'); th = fa.height / 5
        top = fa.crop((0, round(4 * th), fa.width, fa.height)); bot = ba.crop((0, 0, ba.width, round(th)))     # N E W S + the goat joker / five wood backs
        w = 1080; h1 = round(top.height * w / top.width)
        B = Image.new('RGB', (w, h1 * 2)); B.paste(top.resize((w, h1), Image.LANCZOS), (0, 0)); B.paste(bot.resize((w, h1), Image.LANCZOS), (0, h1)); B.save(p, quality=93)
    return 'file://' + p, Image.open(p).size
bandu, (_, bandh) = band()
albcover = 'file://' + R + 'assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg'

# ---------- timeline (seconds) ----------
NC = len(cards); CD = 0.5; C0 = 1.1; CL = 1.3
T = {}; t = 0.0
for k, d in (('hook', 2.4), ('faces', 2.8), ('wood', 2.9), ('chest', 2.1), ('drawers', 2.2), ('mat', 3.0), ('bridge', 2.6), ('match', C0 + (NC - 2) * CD + CL), ('plug', 3.6)):
    T[k] = (t, t + d); t += d
BODY = t
NAVY, PINK, PLUM, LILAC, GREEN, SKY, OAK, CREAM = '#054689', '#c8325f', '#75465e', '#887295', '#879b65', '#a0bbdf', '#b4733f', '#f6e9df'
e = H.escape
def block(color, h, inner, scallop=True):   # a colour block down from the top edge; its lower edge is scalloped like the tiles' dovetail joint
    sc = f'<div style="position:absolute;left:0;right:0;top:{h - 1}px;height:34px;background:radial-gradient(circle at 36px 0,{color} 33px,transparent 34px) 0 0/72px 34px repeat-x"></div>' if scallop else ''
    return f'<div style="position:absolute;left:0;right:0;top:0;height:{h}px;background:{color}"></div>{sc}<div class="tx" style="position:absolute;left:70px;right:70px;top:278px">{inner}</div>'
CSS = f'''@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
@font-face{{font-family:Bit;font-weight:600;src:url({F}/bitter-latin-600-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:{CREAM};position:relative;font-family:Bit}}
.sc{{position:absolute;inset:0;overflow:hidden;display:none}}.sc img{{display:block}}
.k{{font:700 30px Bit;letter-spacing:.22em;text-transform:uppercase}}.h{{font:96px/1.02 Cap}}.q{{font:italic 50px/1.2 PF}}
.tx{{text-align:center}}.tx>*{{will-change:transform,opacity}}
.card{{position:absolute;left:150px;top:318px;width:780px;height:975px;border-radius:26px;box-shadow:0 22px 50px rgba(40,20,50,.28),0 3px 10px rgba(40,20,50,.16);background-size:cover}}'''
S = []
S.append(f'''<div class="sc" id="hook"><img id="hookimg" src="{hook}" style="position:absolute;left:-108px;top:-192px;width:1296px;height:2304px;transform-origin:42% 70%">
<div style="position:absolute;left:0;right:0;top:0;height:860px;background:linear-gradient(rgba(255,255,255,.96) 55%,rgba(255,255,255,.8) 72%,rgba(255,255,255,0))"></div>
<div class="tx" style="position:absolute;left:60px;right:60px;top:282px"><div class="k a" style="color:{PINK}">Meet the exclusive</div>
<div class="h a" style="font-size:128px;color:{NAVY};margin-top:14px">Year of<br>the Goat</div>
<div class="q a" style="color:{PLUM};margin-top:20px;font-size:52px">Mahjong Tiles by Oh My Mahjong</div></div></div>''')
S.append(f'''<div class="sc" id="faces" style="background:#fff"><div style="position:absolute;left:0;right:0;top:580px;bottom:0;overflow:hidden"><img id="facesimg" src="{faces}" style="position:absolute;left:0;top:0;width:2286px;height:1690px;transform-origin:0 0"></div>
{block(PLUM, 600, f'<div class="h a" style="color:#fff;font-size:112px"><span style="color:#f4b9cc">52</span> Pantone<br>colors,</div><div class="q a" style="color:#f6dfe7;margin-top:16px;font-size:54px">exquisite floral details&hellip;</div>')}</div>''')
S.append(f'''<div class="sc" id="wood" style="background:#fff"><img id="woodimg" src="{wood}" style="position:absolute;left:-108px;top:420px;width:1296px;height:1728px;transform-origin:50% 62%">
{block(OAK, 606, f'<div class="k a" style="color:#fbe6cf">And on the back</div><div class="h a" style="color:#fff;font-size:92px;margin-top:14px">Natural dovetailed<br>wood backs</div><div class="q a" style="color:#fff3e4;margin-top:18px;font-size:50px">These tiles seem to match everything.</div>')}</div>''')
S.append(f'''<div class="sc" id="chest" style="background:#cdd7b8"><div style="position:absolute;left:-200px;top:820px;width:1480px;height:1480px;border-radius:50%;background:#dbe3c9"></div>
<img id="chestimg" src="{chest}" style="position:absolute;left:75px;top:650px;width:930px;transform-origin:50% 80%;filter:drop-shadow(0 34px 34px rgba(60,70,30,.30))">
<div class="tx" style="position:absolute;left:70px;right:70px;top:282px"><div class="q a" style="color:{PLUM};font-size:56px">&hellip;and a</div><div class="h a" style="color:{NAVY};font-size:98px;margin-top:6px">lavender<br>lacquered chest.</div></div></div>''')
S.append(f'''<div class="sc" id="drawers" style="background:#fff">{''.join(f'<img class="dr" src="{d}" style="position:absolute;left:-50px;top:660px;width:1180px;height:1180px;transform-origin:50% 50%">' for d in drawers)}
{block(LILAC, 600, f'<div class="q a" style="color:#f3e6f7;font-size:58px">Some dates bring flowers.</div><div class="h a" style="color:#fff;font-size:84px;margin-top:18px">This one brings an<br>entire heirloom.</div>')}</div>''')
S.append(f'''<div class="sc" id="mat" style="background:#e9c9dc"><img id="matimg" src="{mat}" style="position:absolute;left:-160px;top:-190px;width:1400px;height:2300px;transform-origin:50% 55%">
{''.join(f'<img class="tl" src="file://{FD}{k}.png" style="position:absolute;left:{58 + i * 196}px;top:1090px;width:180px;filter:drop-shadow(0 16px 14px rgba(40,20,60,.42))">' for i, k in enumerate(drop))}
{block('#d9577f', 640, f'<div class="k a" style="color:#ffe3ec">Relationship status?</div><div class="h a" style="color:#fff;font-size:88px;margin-top:16px">It&rsquo;s complicated.<br>I came with<br>my own mat. <span style="font-family:Noto Color Emoji;font-size:74px">😂</span></div>')}</div>''')
S.append(f'''<div class="sc" id="bridge" style="background:{PLUM}"><div style="position:absolute;left:-240px;top:980px;width:1560px;height:1560px;border-radius:50%;background:#84526c"></div>
<div class="tx" style="position:absolute;left:84px;right:84px;top:290px"><div class="q a" style="color:#fbeaf0;font-size:62px;line-height:1.22">But we&rsquo;re not letting a little commitment stop us</div><div class="q a" style="color:#f4b9cc;font-size:62px;line-height:1.22;margin-top:8px">from exploring other mahjong mat and rack combinations.</div></div>
{''.join(f'<div class="fan" style="position:absolute;left:{x}px;top:930px;width:660px;height:825px;border-radius:22px;background:url({cards[i]}) center/cover;box-shadow:0 20px 44px rgba(20,5,20,.45);transform-origin:50% 100%"></div>' for i, x in ((2, 10), (1, 410), (0, 210)))}</div>''')
S.append(f'''<div class="sc" id="match"><div id="mbg" style="position:absolute;inset:0"></div>
<div class="k" id="mk" style="position:absolute;left:0;right:0;top:266px;text-align:center;color:{PINK};font-size:31px">Her Oh My Mahjong matches</div>
<div id="stack"></div>
<div id="mname" class="h" style="position:absolute;left:150px;width:780px;top:1310px;display:flex;justify-content:space-between;align-items:baseline;color:{NAVY};font-size:58px;white-space:nowrap"><span id="mn"></span><span id="mc" style="font:700 30px Bit;letter-spacing:.08em;color:{PLUM}"></span></div>
<img id="band" src="{bandu}" style="position:absolute;left:0;top:1424px;width:1080px;box-shadow:0 -14px 30px rgba(40,20,50,.18)"></div>''')
S.append(f'''<div class="sc" id="plug" style="background:{CREAM}">
<div class="tx" style="position:absolute;left:60px;right:60px;top:276px"><div class="a" style="display:inline-block;background:{PINK};color:#fff;font:700 76px Bit;padding:22px 56px;border-radius:90px;box-shadow:0 12px 26px rgba(200,50,95,.32)">Comment MATCH</div>
<div class="q a" style="color:{NAVY};margin-top:26px;font-size:50px">and we&rsquo;ll send you TWO links:</div></div>
<div class="lk" style="position:absolute;left:70px;top:560px;width:450px;height:640px;border-radius:28px;background:#fff;box-shadow:0 16px 36px rgba(6,40,90,.18);overflow:hidden"><div style="height:450px;background:url({albcover}) 50% 42%/cover"></div>
<div style="padding:22px 20px;text-align:center;font:italic 37px/1.18 PF;color:{NAVY}">our curated Year of the Goat match album</div></div>
<div class="lk" style="position:absolute;left:560px;top:560px;width:450px;height:640px;border-radius:28px;background:{NAVY};box-shadow:0 16px 36px rgba(6,40,90,.25);overflow:hidden;text-align:center;color:#fff">
<div class="k" style="margin-top:62px;color:#f4b9cc;font-size:27px">And</div><div style="font:66px/1.04 Cap;margin-top:16px">Find <i style="font-family:PF;font-style:italic;color:#f4b9cc">Your</i><br>Mat-ch&trade;</div>
<div style="font:italic 33px/1.22 PF;margin:28px 28px 0;color:#eaf1fb">where you can create your own mahjong tile, mat, and rack combinations!</div></div>
<div class="tx" style="position:absolute;left:50px;right:50px;top:1250px"><div class="a" style="font:700 44px/1.2 Bit;color:{NAVY}">Save 10% at Oh My Mahjong<br>with code <span style="color:{PINK}">MAHJMATCH</span>!</div></div>
<img src="{bandu}" style="position:absolute;left:0;top:1424px;width:1080px;box-shadow:0 -14px 30px rgba(40,20,50,.18)"></div>''')
JS = '''const T=%s,CARDS=%s,TINTS=%s,NAMES=%s,C0=%s,CD=%s,NC=CARDS.length;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eo=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},back=x=>{x=cl(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const lerp=(a,b,p)=>a+(b-a)*p,hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mix=(a,b,p)=>'rgb('+hex(a).map((v,i)=>Math.round(lerp(v,hex(b)[i],p))).join(',')+')';
function txt(id,u){$$('#'+id+' .a').forEach((el,i)=>{const p=id=='hook'&&i<2?1:eo((u-.12-i*.16)/.42);el.style.opacity=p;el.style.transform='translateY('+(1-p)*46+'px)'})}
const stack=$('#stack');CARDS.forEach((c,i)=>{const d=document.createElement('div');d.className='card';d.style.backgroundImage='url('+c+')';stack.appendChild(d)});
const cardStart=i=>i==0?0:C0+(i-1)*CD;
function render(t){
 for(const k in T){const [a,b]=T[k],el=$('#'+k),on=t>=a-.001&&t<b+.22;el.style.display=on?'block':'none';if(!on)continue;
  const u=t-a,d=b-a,p=u/d;el.style.zIndex=Math.round(a*10);
  // scenes change with a quick upward wipe of the incoming scene
  const w=k=='hook'?1:eio(u/.34);el.style.clipPath=w<1?'inset('+(1-w)*100+'%% 0 0 0)':'none';
  if(k=='hook'){$('#hookimg').style.transform='scale('+lerp(1.16,1.0,eo(p*1.1))+')';txt(k,u)}
  if(k=='faces'){const q=eio(p);$('#facesimg').style.transform='translate('+lerp(-40,-1150,q)+'px,'+lerp(0,-330,q)+'px)';txt(k,u)}
  if(k=='wood'){$('#woodimg').style.transform='scale('+lerp(1.0,1.14,p)+') translateY('+lerp(0,-40,p)+'px)';txt(k,u)}
  if(k=='chest'){const q=back(u/.7);$('#chestimg').style.transform='translateY('+(1-q)*420+'px) scale('+lerp(.9,1,q)*lerp(1,1.04,p)+')';txt(k,u)}
  if(k=='drawers'){const n=$$('#drawers .dr'),seg=d/n.length;n.forEach((im,i)=>{const v=u-i*seg;im.style.opacity=v>=0?1:0;im.style.zIndex=i;const s=eo(v/.3);im.style.transform='translateX('+(1-s)*((i%%2)?-1:1)*160+'px) scale('+lerp(1.06,1.0,cl(v/seg))+')';im.style.clipPath=v>=0&&s<1?'inset(0 '+((i%%2)?(1-s)*100:0)+'%% 0 '+((i%%2)?0:(1-s)*100)+'%%)':'none'});txt(k,u)}
  if(k=='mat'){$('#matimg').style.transform='rotate('+lerp(-5,0,eo(p))+'deg) scale('+lerp(1.12,1.0,eo(p))+')';$$('#mat .tl').forEach((im,i)=>{const v=(u-.75-i*.13)/.42,q=back(v);im.style.opacity=cl(v*4);im.style.transform='translateY('+(1-q)*-260+'px) rotate('+lerp([-14,9,-6,12,-9][i],[-4,3,-1,2,-3][i],q)+'deg)'});txt(k,u)}
  if(k=='bridge'){txt(k,u);$$('#bridge .fan').forEach((c,i)=>{const q=back((u-.35-i*.12)/.6),r=[9,-9,0][i];c.style.transform='translateY('+(1-q)*900+'px) rotate('+r*q+'deg)'})}
  if(k=='match'){let i=0;while(i<NC-1&&u>=cardStart(i+1))i++;const v=u-cardStart(i),q=eo(v/.26);
   $('#mbg').style.background=i==0?TINTS[0]:mix(TINTS[i-1],TINTS[i],cl(v/.3));
   $$('#stack .card').forEach((c,j)=>{if(j>i||j<i-3){c.style.display='none';return}c.style.display='block';c.style.zIndex=j;const rest=((j%%2)?1:-1)*(1.1+(j%%3)*.5);
    if(j==i){c.style.opacity=cl(v/.1);c.style.transform='translateY('+(1-q)*-70+'px) scale('+lerp(1.09,1,q)+') rotate('+lerp(rest*3.2,rest,q)+'deg)'}else{c.style.opacity=1;c.style.transform='rotate('+rest+'deg)'}});
   $('#mn').textContent=NAMES[i];$('#mc').textContent=(i+1)+' of '+NC;const n=eo(v/.2);$('#mname').style.opacity=lerp(.25,1,n);$('#mname').style.transform='translateY('+(1-n)*14+'px)';
   const bp=eo(u/.5);$('#band').style.transform='translateY('+(1-bp)*520+'px)';$('#mk').style.opacity=eo(u/.4)}
  if(k=='plug'){txt(k,u);$$('#plug .lk').forEach((c,i)=>{const q=back((u-.45-i*.16)/.5);c.style.opacity=cl((u-.45-i*.16)*6);c.style.transform='translateY('+(1-q)*120+'px) rotate('+[-2.2,2.2][i]*q+'deg)'})}
 }}''' % (json.dumps(T), json.dumps(cards), json.dumps(tints), json.dumps([c['mat'] for c in OMM]), C0, CD)
PAGE = f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(S)}<script>{JS}</script></body></html>'
open(W + '/reel.html', 'w').write(PAGE)
stills = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')] if '--stills' in sys.argv else None
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + W + '/reel.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    for u in [hook, wood, faces, mat] + cards: pg.evaluate('u=>{const i=new Image();i.src=u;return i.decode()}', u)
    if stills:
        os.makedirs(W + '/stills', exist_ok=True)
        for s in stills: pg.evaluate('t=>render(t)', s); pg.screenshot(path=f'{W}/stills/{s:06.2f}.jpg', type='jpeg', quality=88)
        b.close(); print(W + '/stills', T); sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', W + '/body.mp4'], stdin=subprocess.PIPE)
    for f in range(round(BODY * FPS)):
        pg.evaluate('t=>render(t)', f / FPS); ff.stdin.write(pg.screenshot(type='jpeg', quality=96))
    ff.stdin.close(); assert ff.wait() == 0; b.close()
# the approved animated end card, untouched (same motion, speed, rows, hold): only its set line reads Year of the Goat
if not os.path.exists(OUT + 'endcard.mp4'): subprocess.check_call([sys.executable, R + 'scripts/social/reels/set_endcard.py', 'Year of the Goat', OUT])
open(W + '/l.txt', 'w').write(f"file '{W}/body.mp4'\nfile '{OUT}endcard.mp4'\n")
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + '/l.txt', '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', OUT + f'{KEY}-reel.mp4'])
dur = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT + f'{KEY}-reel.mp4']).decode().strip()
json.dump({'scenes': T, 'body_s': BODY, 'total_s': float(dur), 'omm_cards_in_her_order': [c['mat'] for c in OMM]}, open(OUT + 'timeline.json', 'w'), indent=1)
print(OUT + f'{KEY}-reel.mp4', dur, 's')
