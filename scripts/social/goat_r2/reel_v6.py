#!/usr/bin/env python3
"""Year of the Goat launch reel, v6 (Dec 11 2026): v5.2 with Tiffany's ROUND 5 reel notes (12:49am; docs/social/year-of-the-goat-feedback-dec10.md).
ONE reel that also works as a story: a thin LINK BAR (x 240-840, y 1620-1740) stays free of our text and key imagery in every frame; everything
else comes down to it and is bigger. What changed from v5.2, and nothing else:
  BAGGAGE FRAME    the chest sits lower and larger (y 600-1602). The separate heirloom scene is GONE: the frame stays, same words, and the picture
                   simply changes, stop-motion, through the four drawer photos as transparent cut-outs (no slide, no fade).
  STICKERS         "super versatile" and "soulmates" are clean white pill labels in navy italic (no handwriting, no tilt, no coloured block).
  MATCH CARDS      her top FOUR Oh My Mahjong match cards, two by two, 452 x 565 each (were nine at 276 x 345), down to y 1494; one heading
                   line; they arrive together once and hold (8.5s). No staggered pops.
  ALBUM CTA        the album is the same size as the Find Your Mat-ch phone area: the cover opens like an album (page turn), then an arrow
                   advances through match mock-up cards where only the mat changes. "Browse 59+ Year of the Goat tiles match mock-up cards".
  FYM FRAME        the phone is larger with clear air around it; the stray "create your own" line is gone; content runs down to the link bar.
  OMM RACKS        not yet: waiting on the app change that allows them with a note (Main will say when it is live). Swipes unchanged.
  UNTOUCHED        opening frame, faces, backs (except its sticker's style), "It's complicated" (except its sticker's style), the mat wall, end card.
Encode: scripts/social/reels/encode_hq.py (raw RGB in, one libx264 High pass). Silent: she adds Glamorous (Fergie ft. Ludacris).
Usage: python3 scripts/social/goat_r2/reel_v6.py [--stills t1,t2,..]
  -> assets/social/year-of-the-goat-launch/reel/v6/  (year-of-the-goat-reel.mp4, story-link-preview.png, cover.jpg, timeline.json, .lines.json)"""
import os, sys, json, subprocess, html as H
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; B = R + f'assets/social/{KEY}-launch/'; A = B + 'r2/'; OUT = B + 'reel/v6/'; os.makedirs(OUT, exist_ok=True)
W = os.environ.get('GOAT_REEL_TMP', '/home/claude/goat8/reel/'); os.makedirs(W, exist_ok=True); CACHE = os.environ.get('GOAT_CACHE', '/home/claude/goat4/cache/')
F = R + 'scripts/social/tileprofile/fonts'; L = R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/'; HOL = R + 'scripts/covers/holiday/'
D = json.load(open(A + 'data.json')); M = {d['n']: d for d in D['mats']}; OMM = [M[n] for n in D['omm']]
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
VARIANT = 'B'; STORY = False
sys.path.insert(0, R + 'scripts/social/reels'); from encode_hq import Encoder, gate
sys.path.insert(0, R + 'scripts/social'); import textfit; CLIP = arg('--clip'); FPS = 30
fu = lambda p: 'file://' + p

def cut(src, box, size, name, q=92):
    p = W + name
    if not os.path.exists(p):
        im = Image.open(src).convert('RGB')
        if box: im = im.crop(box)
        im.resize(size, Image.LANCZOS).save(p, quality=q)
    return fu(p)
split = cut(R + 'assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5@2x.jpg', None, (2928, 1920), 'split.jpg')
faces = cut(L + '08-Tile_Yoga_a.jpg', (571 - 8, 1138 - 8, 571 + 9 * 280 + 272, 1138 + 4 * 373 + 364), (2424, 1651), 'faces.jpg')     # 10 x 5 tiles
side = cut(L + '11-Tile_Yoga_c.jpg', (1000, 1750, 3400, 4350), (2400, 2600), 'side.jpg')   # native pixels: the scene pushes in to 1.75x of a 1680px-wide layout
mat = cut(R + 'assets/albums/year-of-the-goat/adds/oh-my-mahjong-year-of-the-goat-mat.jpg', None, (1500, 1522), 'mat.jpg')
cover = fu(R + 'assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg'); rcover = cover   # the standard album cover (fixed Dec 10: big logo, 'Year of the / Goat Tiles')
cards = []
for d in OMM:
    p = W + f'card{d["n"]:02d}.jpg'
    if not os.path.exists(p): Image.open(CACHE + f'c/{d["n"]:02d}.jpg').convert('RGB').resize((752, 940), Image.LANCZOS).save(p, quality=90)
    cards.append(fu(p))
mats = [fu(A + d['img']) for d in OMM]
FYM3 = json.load(open(A + 'fym3/meta.json'))['screens']   # fym_capture_r3.py: real app screens, only mats IN her album (Goat, Anastasia, Flor de Oro, Chantilly, Jade), racks that CONTRAST with each mat (the Goat mat keeps her lilac pick). Heron is never shown.
assert all(x['mat'] in {d['mat'] for d in OMM} for x in FYM3), 'a phone screen shows a mat that is not in the album'
screens = [fu(A + x['img']) for x in FYM3]
chest = fu(A + 'p/chest-open.png'); drawers = [fu(A + f'p/drawer-{i}.png') for i in (1, 2, 3, 4)]
T_ = lambda k: fu(A + f't/{k}.png')
NAVY, PINK, PLUM, LILAC, GREEN, BIRCH, CREAM = '#054689', '#c8325f', '#75465e', '#887295', '#cdd7b8', '#b4733f', '#f6e9df'
PEACH, DGREEN = '#f8cfba', '#56753f'
# v5 (Tiffany 11:45pm): the ACTUAL colours of Oh My Mahjong's open-chest photo (03-Tile_Yoga_Top.jpg), sampled by hue range, lit pixels' median:
# chest lacquer LILAC #d5c0d3 (all-pixel median #bba6bb), lid lining CORAL #de9d96 (median #bc786f); jade tray green #72a69e is from the drawer photo (04).
# Light grounds get DARK text (aubergine, a deep shade of her plum face colour); the lilac is never darkened.
CLILAC, CORAL, AUB, DCORAL = '#d5c0d3', '#de9d96', '#4b2a45', '#b9544a'

# ---------- timeline ----------
NC = len(cards); CD = 0.40
MATCH_D = 8.5
SC = (('open', 2.6), ('faces', 4.0), ('backs', 3.8), ('chest', 7.0), ('mat', 4.6), ('field', 4.6), ('match', MATCH_D), ('cta', 8.4))
if CLIP: SC = tuple((k, d) for k, d in SC if k == CLIP)
T = {}; t = 0.0
for k, d in SC: T[k] = (round(t, 3), round(t + d, 3)); t += d
BODY = t
heart = lambda n, c='#fff': f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" style="vertical-align:-{round(n*.14)}px"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="{c}"/></svg>'
label = lambda t, bg='#fff', fg=PINK: f'<div class="a lab" style="display:inline-block;background:{bg};color:{fg};font:700 30px Bit;letter-spacing:.2em;text-transform:uppercase;padding:13px 30px 12px;border-radius:99px;box-shadow:0 6px 16px rgba(30,10,40,.18)">{t} {heart(28, fg)}</div>'
CSS = f'''@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;font-weight:400;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:PF;font-style:italic;font-weight:600;src:url({F}/playfair-display-latin-600-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
@font-face{{font-family:Bit;font-weight:600;src:url({F}/bitter-latin-600-normal.woff2)}}
@font-face{{font-family:Hand;src:url({F}/Caveat-Bold.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:{CREAM};position:relative;font-family:Bit}}
.sc{{position:absolute;inset:0;overflow:hidden;display:none}}.sc img{{display:block}}
.h{{font:96px/1.02 Cap}}.q{{font:italic 50px/1.2 PF}}.tx{{position:absolute;left:64px;right:64px;top:268px;text-align:center}}.tx>*{{will-change:transform,opacity}}
.stk{{position:absolute;font:italic 600 58px/1 PF;color:{NAVY};background:#fff;padding:20px 40px 24px;border-radius:99px;box-shadow:0 10px 26px rgba(30,20,60,.22);white-space:nowrap}}'''
S = []
# 1. the opening frame = the reel cover (our purple panel + frame, Oh My Mahjong's logo large, the title never orphaned)
S.append(f'''<div class="sc" id="open"><img id="openbg" src="{split}" style="position:absolute;left:-924px;top:0;width:2928px;height:1920px;transform-origin:50% 50%">
<div style="position:absolute;left:87px;top:526px;width:906px;height:868px;background:rgba(128,106,150,.93)"></div>
<div style="position:absolute;left:87px;top:526px;width:906px;height:868px;background:url({HOL}frame3.png) center/100% 100%"></div>
<div style="position:absolute;left:87px;top:566px;width:906px;text-align:center;color:#fbf6ee">
<img src="{HOL}omm_white.png" style="height:232px;margin:0 auto">
<div style="font:700 30px Bit;letter-spacing:.3em;text-transform:uppercase;margin-top:30px;color:#f6dfe7">Meet the</div>
<div style="font:98px/1 Cap;margin-top:12px;white-space:nowrap;text-shadow:0 2px 8px rgba(0,0,0,.18)">Year of the Goat</div>
<div style="font:italic 600 60px/1 PF;margin-top:14px;color:#fbeaf0">Mahjong Tiles</div></div>
<img src="{HOL}ourlogo.png" style="position:absolute;left:260px;top:1178px;width:560px"><img src="{R}scripts/covers/tagbar_fym.png" style="position:absolute;left:350px;top:1276px;width:380px"></div>''')
# 2. the faces (4s): words up top with room under them, a clean straight edge, the faces fill the rest of the frame
S.append(f'''<div class="sc" id="faces" style="background:#fff"><div style="position:absolute;left:0;right:0;top:556px;bottom:0;overflow:hidden"><img id="facesimg" src="{faces}" style="position:absolute;left:0;top:0;width:2424px;height:1651px;transform-origin:0 0"></div>
<div style="position:absolute;left:0;right:0;top:0;height:556px;background:{CLILAC}"></div><div style="position:absolute;left:0;right:0;top:556px;height:10px;background:{CORAL}"></div>
<div class="tx" style="top:176px">{label('My type')}<div class="h a" style="color:{AUB};font-size:70px;line-height:1.06;margin-top:22px">Someone who can handle<br>all <span style="color:{DCORAL}">52 shades</span> of me.</div>
<div class="q a" style="color:{AUB};margin-top:18px;font-size:44px">52 Pantone colors, exquisite floral details</div></div></div>''')
# 3. the backs: a photo not used anywhere else in the reel; the camera starts on the tile face and tilts down to the dovetail joint
S.append(f'''<div class="sc" id="backs" style="background:#fff"><img id="sideimg" src="{side}" style="position:absolute;left:0;top:0;width:1680px;height:1820px;transform-origin:0 0">
<div style="position:absolute;left:0;right:0;top:0;height:512px;background:{BIRCH}"></div><div style="position:absolute;left:0;right:0;top:512px;height:10px;background:#f3d9bd"></div>
<div class="tx" style="top:180px"><div class="h a" style="color:#fff;font-size:80px">Birchwood backs,<br>a dovetail joint</div>
<div class="q a" style="color:#fff3e4;margin-top:20px;font-size:46px">These tiles seem to match everything.</div></div>
<div class="stk" id="stk1" style="left:300px;top:1340px;transform-origin:50% 50%">super versatile</div></div>''')
CT = 600   # v6: lower and larger (850 x 1002 box, ends y 1602, just above the link bar). v5.2:  # chest top: 800px wide = 943px tall, so the whole chest ends at y ~1443, clear of the caption band (v3: it ran to y 1830)
# 4. the chest (her favourite frame): same green, the handles now see-through, everything a little higher
S.append(f'''<div class="sc" id="chest" style="background:{GREEN}"><div style="position:absolute;left:-200px;top:600px;width:1480px;height:1480px;border-radius:50%;background:#dbe3c9"></div><div style="position:absolute;right:-180px;top:1180px;width:640px;height:640px;border-radius:50%;background:{PEACH}"></div>
<div id="chestimg" style="position:absolute;left:115px;top:{CT}px;width:850px;height:1002px;transform-origin:50% 80%"><img class="cb" src="{chest}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 34px 34px rgba(60,70,30,.30))">''' + ''.join(f'<img class="cb" src="{d}" style="position:absolute;left:5%;top:4%;width:90%;height:92%;object-fit:contain;display:none;filter:drop-shadow(0 30px 30px rgba(60,70,30,.28))">' for d in drawers) + f'''</div>
<div class="tx" style="top:176px">{label('Most likely to', '#fff', PINK)}<div class="h a" style="color:{NAVY};font-size:74px;margin-top:22px">Show up with baggage:</div>
<div class="q a" style="color:#5a4a7a;font-size:50px;margin-top:14px;font-weight:600">a gorgeous lavender and gold<br>lacquered chest</div></div></div>'''.replace('%(ct)s', str(CT)))
# 5. (v6) the heirloom scene is gone: the baggage frame blinks through the drawer photos instead
# 6. her own mat: the punchline under RELATIONSHIP STATUS, smaller words, more mat, a "soulmates" sticker
drop = ['joker-1', 'bam-1', 'flower-1', 'dragon-green', 'dot-7']
S.append(f'''<div class="sc" id="mat" style="background:#e9c9dc"><img id="matimg" src="{mat}" style="position:absolute;left:-90px;top:464px;width:1260px;height:1279px;transform-origin:50% 50%">
{''.join(f'<img class="tl" src="{T_(k)}" style="position:absolute;left:{70 + i * 192}px;top:1206px;width:172px;filter:drop-shadow(0 16px 14px rgba(40,20,60,.42))">' for i, k in enumerate(drop))}
<div style="position:absolute;left:0;right:0;top:0;height:452px;background:#d9577f"></div>
<div class="tx" style="top:176px">{label('Relationship status')}<div class="h a" style="color:#fff;font-size:66px;line-height:1.08;margin-top:22px">It&rsquo;s complicated.<br>I came with my own mat&hellip;</div></div>
<div class="stk" id="stk2" style="left:610px;top:560px;transform-origin:50% 50%">soulmates {heart(44, '#f56c8c')}</div></div>''')
# 7. ...but I play the field: the whole frame is her Oh My Mahjong mats, current and retired, moving
def col(ms, x, i):
    cells = ''.join(f'<div style="width:344px;height:344px;margin-bottom:16px;border-radius:24px;background:url({m}) center/cover;box-shadow:0 6px 16px rgba(40,30,60,.20)"></div>' for m in ms * 2)
    return f'<div class="fcol" data-i="{i}" style="position:absolute;left:{x}px;top:0;will-change:transform">{cells}</div>'
S.append(f'''<div class="sc" id="field" style="background:#fff">{col(mats[0:7], 8, 0)}{col(mats[7:14], 368, 1)}{col(mats[14:21], 728, 2)}
<div id="fplate" style="position:absolute;left:60px;right:60px;top:150px;background:rgba(255,255,255,.97);border-radius:44px;padding:44px 26px 46px;text-align:center;box-shadow:0 18px 50px rgba(40,30,60,.26)">
<div class="h" style="color:{NAVY};font-size:88px">&hellip;but I like to<br>play the field.</div><div class="q" style="color:{PINK};font-size:44px;margin-top:20px;font-weight:600">20+ Oh My Mahjong mats,<br>current and retired</div></div></div>''')
# 8. the match cards, three versions
HEAD = f'<div id="mhead" style="position:absolute;left:0;right:0;top:262px;text-align:center"><div style="font:700 28px Bit;letter-spacing:.24em;text-transform:uppercase;color:{PINK}">Our favorite</div><div class="h" style="color:{NAVY};font-size:64px;margin-top:10px">Oh My Mahjong match cards</div></div>'
strip = '<div id="mstrip" style="position:absolute;left:0;top:1614px;display:flex;gap:14px;will-change:transform">' + ''.join(f'<div style="flex:none;width:290px;height:290px;border-radius:20px;background:url({m}) center/cover;box-shadow:0 6px 14px rgba(40,20,50,.22)"></div>' for m in mats * 2) + '</div>'
# v5: fill the screen (like the Christmas reels): her top nine Oh My Mahjong match cards, 3 x 3, from the top of the frame, each one whole
GW_, GH_, GX_, GY_ = 452, 565, 24, 24
S.append(f'''<div class="sc" id="match" style="background:#fff"><div id="mgrid" style="position:absolute;inset:0">
<div id="mhead" style="position:absolute;left:0;right:0;top:196px;text-align:center"><div class="h" style="color:{NAVY};font-size:58px;line-height:1.08">Our favorite Oh My Mahjong<br>match cards</div></div>
{''.join(f'<div class="gc" style="position:absolute;left:{40 + (i % 2) * (GW_ + GX_)}px;top:{352 + (i // 2) * (GH_ + GY_)}px;width:{GW_}px;height:{GH_}px;border-radius:20px;background:url({cards[i]}) center/cover;box-shadow:0 10px 24px rgba(40,30,60,.22),0 2px 6px rgba(40,30,60,.12)"></div>' for i in range(4))}</div></div>''')
# 9. the CTA: Comment MATCH, 2 links: the album as a book of match cards + a phone running the real Find Your Mat-ch
PW, PH_ = 424, 874; K = PW / 1170.0
pill = lambda t: f'<span style="display:inline-block;background:{NAVY};color:#fff;font:700 33px Bit;padding:11px 24px;border-radius:99px;white-space:nowrap;box-shadow:0 8px 18px rgba(5,40,90,.25)">{t}</span>'
PW, PH_ = 466, 961; K = PW / 1170.0; AW, AH = 440, 550
S.append(f"""<div class="sc" id="cta" style="background:{CREAM}">
<div class="tx" style="top:176px"><div class="a" style="display:inline-block;background:{PINK};color:#fff;font:700 84px Bit;padding:22px 60px;border-radius:99px;box-shadow:0 14px 30px rgba(200,50,95,.34)">Comment MATCH</div>
<div class="h a" style="color:{NAVY};font-size:64px;margin-top:26px">We&rsquo;ll send you 2 links.</div></div>
<div class="cl" style="position:absolute;left:36px;width:{AW}px;top:500px;text-align:center">{pill('1 &nbsp;Our match album')}</div>
<div class="cl" style="position:absolute;left:532px;width:{PW}px;top:500px;text-align:center">{pill('2 &nbsp;Find <i style="font:italic 600 35px PF">Your</i> Mat-ch&trade;')}</div>
<div id="gal" style="position:absolute;left:36px;top:640px;width:{AW}px;height:900px;perspective:1800px">
 <div style="position:absolute;left:-10px;top:-10px;width:{AW + 20}px;height:{AH + 20}px;border-radius:22px;background:#fff;box-shadow:0 18px 44px rgba(60,40,40,.22)"></div>
 {''.join(f'<div class="pg" style="position:absolute;left:0;top:0;width:{AW}px;height:{AH}px;border-radius:14px;background:url({cards[i]}) center/cover"></div>' for i in (0, 1, 2, 3, 4))}
 <div id="gcover" style="position:absolute;left:0;top:0;width:{AW}px;height:{AH}px;border-radius:14px;background:url({rcover}) center/cover;transform-origin:0 50%;backface-visibility:hidden;box-shadow:6px 0 18px rgba(60,30,40,.25)"></div>
 <div id="garrow" style="position:absolute;left:{AW - 108}px;top:{AH // 2 - 46}px;width:92px;height:92px;border-radius:50%;background:{NAVY};box-shadow:0 8px 18px rgba(5,40,90,.35);display:flex;align-items:center;justify-content:center"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M9 4l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
 <div id="gline" style="position:absolute;left:-10px;right:-10px;top:{AH + 44}px;text-align:center;font:italic 600 37px/1.18 PF;color:{NAVY}">Browse <b style="color:{PINK};font-weight:600">59+</b> Year of the Goat tiles match mock-up cards</div></div>
<div id="ph" style="position:absolute;left:532px;top:630px;width:{PW}px;height:{PH_}px;border-radius:66px;background:#fff;box-shadow:0 0 0 4px #d6d8df,0 0 0 15px #fff,0 0 0 18px #cfd2da,0 30px 60px rgba(30,20,60,.34)">
 <div style="position:absolute;inset:0;border-radius:66px;overflow:hidden;background:#fff">{''.join(f'<div class="scr" style="position:absolute;inset:0;background:url({s}) top center/100% auto no-repeat"></div>' for s in screens)}
 <div id="fly" style="position:absolute;left:{36*K}px;top:{150*K}px;width:{1098*K}px;height:{1266*K}px;border-radius:{60*K}px;overflow:hidden;box-shadow:0 10px 24px rgba(30,20,60,.3);transform-origin:50% 120%"><div id="flyi" style="position:absolute;left:{-36*K}px;top:{-150*K}px;width:{PW}px;height:{PH_}px;background-size:100% auto;background-repeat:no-repeat"></div>
 <div id="fst" style="position:absolute;right:20px;top:20px;width:120px;height:120px;border-radius:50%;background:#f56c8c;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(200,50,95,.45)">{heart(72)}</div></div></div>
 <div style="position:absolute;left:50%;top:14px;width:140px;height:34px;margin-left:-70px;border-radius:99px;background:#16171c"></div></div></div>""")
S = [s for s in S if any(f'id="{k}"' in s for k in T)]

JS = '''const T=%s,NAMES=%s,RET=%s,TINTS=%s,NC=%d,CD=%s,VAR=%s,SCRN=%d;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eo=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},back=x=>{x=cl(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const lerp=(a,b,p)=>a+(b-a)*p,hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mix=(a,b,p)=>'rgb('+hex(a).map((v,i)=>Math.round(lerp(v,hex(b)[i],p))).join(',')+')';
function txt(id,u,d0=.14,st=.2){$$('#'+id+' .tx .a').forEach((el,i)=>{const p=eo((u-d0-i*st)/.42);el.style.opacity=p;el.style.transform='translateY('+(1-p)*40+'px)'})}
function pop(el,v,rot){const q=back(v/.38);el.style.opacity=cl(v*8);el.style.transform='rotate('+rot+'deg) scale('+lerp(.4,1,q)+')'}
function render(t){
 for(const k in T){const [a,b]=T[k],el=$('#'+k);if(!el)continue;const on=t>=a-.001&&t<b+.24;el.style.display=on?'block':'none';if(!on)continue;
  const u=t-a,d=b-a,p=u/d;el.style.zIndex=Math.round(a*10)+1;
  const w=(k=='open'||a==0)?1:eio(u/.36);el.style.clipPath=w<1?'inset('+(1-w)*100+'%% 0 0 0)':'none';
  if(k=='open'){$('#openbg').style.transform='scale('+lerp(1.0,1.07,p)+')'}
  if(k=='faces'){const q=eio(cl(p*1.02));$('#facesimg').style.transform='translate('+lerp(-20,-1010,q)+'px,'+lerp(-10,-560,q)+'px) scale(1.12)';txt(k,u,.12,.5)}
  if(k=='backs'){const q=eio(cl((u-.15)/1.9));$('#sideimg').style.transform='translate('+lerp(-630,-1313,q)+'px,'+lerp(305,-476,q)+'px) scale('+lerp(1.3,1.75,q)+')';txt(k,u,.12,.5);
   pop($('#stk1'),u-1.9,0)}
  if(k=='chest'){const cb=$$('#chest .cb'),bi=u<3.0?0:Math.min(4,1+Math.floor((u-3.0)/.9));cb.forEach((c,i)=>c.style.display=i==bi?'block':'none');const q=back(u/.7);$('#chestimg').style.transform='translateY('+(1-q)*420+'px) scale('+lerp(.9,1,q)+')';txt(k,u,.1,.3)}
  if(k=='mat'){$('#matimg').style.transform='rotate('+lerp(-3,0,eo(p))+'deg) scale('+lerp(1.12,1.0,eo(p))+')';$$('#mat .tl').forEach((im,i)=>{const v=(u-.7-i*.12)/.42,q=back(v);im.style.opacity=cl(v*4);im.style.transform='translateY('+(1-q)*-240+'px) rotate('+lerp([-14,9,-6,12,-9][i],[-4,3,-1,2,-3][i],q)+'deg)'});txt(k,u,.1,.4);pop($('#stk2'),u-1.5,0)}
  if(k=='field'){$$('#field .fcol').forEach(c=>{const i=+c.dataset.i,P=360*7,sp=150;let y=((u+1.3)*sp+i*230)%%P;c.style.transform='translateY('+((i%%2)?(y-P):(-y))+'px)'});const q=back((u-.25)/.5);$('#fplate').style.opacity=cl((u-.25)*6);$('#fplate').style.transform='scale('+lerp(.8,1,q)+')'}
  if(k=='match'){const hp=eo(u/.4),mh=$('#mhead');mh.style.opacity=hp;mh.style.transform='translateY('+(1-hp)*30+'px)';
   const gq=eo((u-.3)/.7);$$('#match .gc').forEach(c=>{c.style.opacity=gq;c.style.transform='translateY('+(1-gq)*24+'px)'})}
  if(k=='cta'){txt(k,u,.08,.3);const bq=back((u-.4)/.6);$('#gal').style.opacity=cl((u-.4)*5);$('#gal').style.transform='translateY('+(1-bq)*120+'px)';
   // the album: the cover opens once (page turn about its spine), then the arrow advances and only the mat changes
   const tq=eio(cl((u-1.5)/.9));$('#gcover').style.transform='rotateY('+(-tq*178)+'deg)';$('#gcover').style.opacity=tq>.98?0:1;
   const a0=2.9,ad=1.15,ai=cl(Math.floor((u-a0)/ad)+1,0,4),af=u<a0?1:((u-a0)%%ad)/ad;$$('#gal .pg').forEach((c,i)=>{c.style.opacity=i<ai?1:(i==ai?(ai==0?1:cl(af/.22)):0)});
   const ap=u>a0-.25&&ai<4||u<a0?Math.max(0,1-Math.abs(((u-a0+ad)%%ad)/ad-.95)*12):0;$('#garrow').style.transform='scale('+(1+.14*ap)+')';$('#garrow').style.opacity=cl((u-1.9)*4);$('#gline').style.opacity=cl((u-1.2)*4);
   const pq=back((u-.6)/.6);$('#ph').style.opacity=cl((u-.6)*5);$('#ph').style.transform='translateY('+(1-pq)*160+'px)';$$('#cta .cl').forEach((c,i)=>{c.style.opacity=cl((u-1.2-i*.2)*5)});
   // real Find Your Mat-ch screens: the mat card flies right with a heart, the next mat is already under it; the phone never moves
   const s0=2.0,sd=1.45,n=cl(Math.floor((u-s0)/sd),-1,SCRN-2),fr=n<0?0:cl(((u-s0)-n*sd)/sd),cur=Math.max(0,n+(n<0?0:0)),sw=n>=0?eio(cl((fr-.42)/.5)):0;
   const showing=n<0?0:n, next=Math.min(SCRN-1,showing+1);
   $$('#cta .scr').forEach((s,j)=>{s.style.display=(n<0?j==0:j==(sw>0?next:showing))?'block':'none'});   // the screen under the card is the SAME mat until the swipe starts (its thumbnails match the card)
   const fly=$('#fly');$('#flyi').style.backgroundImage=getComputedStyle($$('#cta .scr')[showing]).backgroundImage;
   if(n<0){fly.style.display='none'}else{fly.style.display=sw>=1?'none':'block';fly.style.transform='translateX('+sw*620+'px) rotate('+sw*20+'deg)';$('#fst').style.opacity=cl((fr-.2)*7);$('#fst').style.transform='scale('+lerp(.4,1,back((fr-.2)/.25))+')'}
   if(n>=0&&sw>=1){$$('#cta .scr').forEach((s,j)=>{s.style.display=j==next?'block':'none'})}
  }
 }}''' % (json.dumps(T), json.dumps([d['mat'] for d in OMM]), json.dumps([d['retired'] for d in OMM]),
          json.dumps(['#%02x%02x%02x' % tuple(int(int(d['col'][i:i + 2], 16) * .30 + v * .70) for i, v in ((1, 250), (3, 244), (5, 238))) for d in OMM]), NC, CD, json.dumps(VARIANT), len(screens))
BAND = (f'<div id="band" style="position:absolute;left:0;right:0;top:1480px;bottom:0;background:#fbf6ef;z-index:9999;box-shadow:0 -6px 18px rgba(60,40,40,.10)">'
        f'<div id="mock" style="display:none;position:absolute;left:290px;top:36px;width:500px;height:108px;border-radius:26px;background:#fff;box-shadow:0 6px 18px rgba(30,20,60,.25);font:700 40px/108px Bit;color:#0a66c2;text-align:center">&#128279; YEAR OF THE GOAT</div>'
        f'<div style="position:absolute;left:0;right:0;top:176px;text-align:center;font:46px/1 Hand;color:{PINK}">&uarr; tap for the match album</div></div>') if STORY else ''
PAGE = f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(S)}{BAND}<script>{JS}</script></body></html>'
open(W + 'reel.html', 'w').write(PAGE)
stills = [float(x) for x in arg('--stills').split(',')] if arg('--stills') else None
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + W + 'reel.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
    for uu in [split, faces, side, mat, chest, rcover] + cards + mats + screens + drawers: pg.evaluate('u=>{const i=new Image();i.src=u;return i.decode().catch(()=>0)}', uu)
    if stills is not None:
        sd = W + f'stills{VARIANT}/'; os.makedirs(sd, exist_ok=True)
        for s in stills: pg.evaluate('t=>render(t)', s); pg.screenshot(path=f'{sd}{s:06.2f}.jpg', type='jpeg', quality=86)
        b.close(); print(sd, json.dumps(T)); sys.exit()
    END = B + 'reel/v2/endcard.mp4'; assert os.path.exists(END), 'approved end card missing'
    final = OUT + ('reel-for-story.mp4' if STORY else f'{KEY}-reel.mp4'); enc = Encoder(final, crf=8)   # CRF 15 gave 5.8 Mbps on this reel (long held scenes), under the 8 Mbps gate; a lower CRF = higher quality and clears the gate
    for f in range(round(BODY * FPS)):
        pg.evaluate('t=>render(t)', f / FPS); enc.add_png(pg.screenshot(type='png'))
    fit = None
    if STORY:
        # the approved end card, fitted whole above the band (832 x 1480, centred); the band itself comes from the page so it is identical on every frame
        pg.evaluate("()=>{document.querySelectorAll('.sc').forEach(e=>e.style.display='none');document.body.style.background='#fbe3ea'}")
        base = Image.open(__import__('io').BytesIO(pg.screenshot(type='png'))).convert('RGB')
        def fit(im):
            c = base.copy(); c.paste(Image.new('RGB', (1080, 1480), im.getpixel((6, 6))), (0, 0)); c.paste(im.resize((832, 1480), Image.LANCZOS), (124, 0)); return c
        pg.evaluate("t=>{document.body.style.background='';render(t);document.getElementById('mock').style.display='block'}", T['chest'][0] + 2.5)
        pg.screenshot(path=OUT + 'story-link-preview.png')
    # text audit (scripts/social/textfit.py): line boxes of every scene at its settled moment -> sidecar for layout_lint.py (report only: approved scenes are not re-set)
    LB = []
    for k, (t0, t1) in T.items(): pg.evaluate('t=>render(t)', t1 - .3); LB += [dict(x, scene=k) for x in textfit.audit(pg, False) if x['box'][1] < (1480 if STORY else 1920) and 'screen' not in x['text'].lower()]
    json.dump(LB, open(final + '.lines.json', 'w'), indent=0)
    if not STORY:   # where the link sticker goes when she shares the reel to her story: a real frame + a MOCK sticker in the link zone
        pg.evaluate("t=>{render(t);const m=document.createElement('div');m.style.cssText='position:absolute;left:290px;top:1626px;width:500px;height:108px;border-radius:26px;background:#fff;box-shadow:0 6px 18px rgba(30,20,60,.25);font:700 40px/108px Bit;color:#0a66c2;text-align:center;z-index:99999';m.textContent='\\u{1F517} YEAR OF THE GOAT';document.body.appendChild(m)}", T['chest'][0] + 2.5)
        pg.screenshot(path=OUT + 'story-link-preview.png')
    b.close(); enc.add_clip(END, fit); enc.close()
# the approved animated end card goes through the SAME single encode (decoded frames, unchanged for the reel); nothing is joined and re-encoded afterwards
ok, mbps, dur = gate(final); print('BITRATE GATE', 'PASS' if ok else 'FAIL', mbps, 'Mbps'); assert ok, 'reel below 8 Mbps: re-render'
import shutil; shutil.copy(R + 'assets/covers/albums/reel-tall/year-of-the-goat.jpg', OUT + 'cover.jpg')   # the standard reel cover (112px logo, the grid standard)
if not STORY: json.dump({'scenes': T, 'body_s': BODY, 'total_s': dur, 'mbps': mbps, 'encode': 'raw RGB -> libx264 High CRF 15 slow, one pass (encode_hq.py)', 'match_cards': 'fill-the-screen 3x3 (her top nine)', 'end_card': 'reel/v2/endcard.mp4 (approved; decoded into the single encode)', 'omm_cards_in_her_order': [d['mat'] for d in OMM], 'fym_screens': [x['mat'] + ' + ' + x['racks'] for x in FYM3]}, open(OUT + 'timeline.json', 'w'), indent=1)
print(final, dur, 's', mbps, 'Mbps')
