#!/usr/bin/env python3
"""Year of the Goat launch reel, v3 (Dec 10 2026): rebuilt frame by frame from Tiffany's reel notes
(docs/social/year-of-the-goat-feedback-dec10.md, PART 2 + the reel lines of PART 1). Her point -> what this does:
  COVER / OPENING FRAME   our purple panel + frame styling, on the faces|backs photo; "Year of the Goat" on ONE line (never orphaned),
                          "Mahjong Tiles" under it; Oh My Mahjong's logo large. cover.jpg = this frame.
  FACES                   no scallop, no edge graphic; words moved UP with room under them; stays 4s (the most colour); dating thread: MY TYPE
  BACKS                   a photo used nowhere else in the reel (the side view); the camera frames the TILE and tilts down to the dovetail joint;
                          a "super versatile" sticker with an arrow; "These tiles seem to match everything."
  CHEST                   "She comes with baggage: a gorgeous lavender and gold lacquered chest"; the clear handles show the green through
                          them (no white); everything sits higher
  HEIRLOOM                calm: the four drawers settle into a grid one after another and hold; time to read
  HER OWN MAT             RELATIONSHIP STATUS -> "It's complicated. I came with my own mat." no emoji, smaller words, more mat, a "soulmates" sticker
  ...BUT I PLAY THE FIELD the whole frame filled with her 20+ current AND retired Oh My Mahjong mats (moving wall); Oh My Mahjong only
  MATCH CARDS             "Our favorite Oh My Mahjong match cards": big cards with breathing room, nothing touching, no tiles strip under them.
                          THREE versions for her to pick: A moving carousel (in the reel), B full-frame wall, C swipe-right deck (clips)
  CTA                     "Comment MATCH. We'll send you 2 links." + the album as a BOOK of match cards + a PHONE running the real
                          Find Your Mat-ch (1.25.18, live) with the Goat tiles on Oh My Mahjong mats, swiping. No "Mahj Matchmaker" here.
  END CARD                the approved animated end card, byte for byte (assets/.../reel/v2/endcard.mp4 from set_endcard.py). Not touched.
Safe zones: no words above y=260 or below y=1580; pictures and colour run to the edges. Silent: she adds Glamorous (Fergie ft. Ludacris).
Usage: python3 scripts/social/goat_r2/reel_v3.py [--stills t1,t2,..] [--variant A|B|C] [--clip match]
  -> assets/social/year-of-the-goat-launch/reel/v3/  (year-of-the-goat-reel.mp4, cover.jpg, timeline.json, match-cards-B.mp4, match-cards-C.mp4)"""
import os, sys, json, subprocess, html as H
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; B = R + f'assets/social/{KEY}-launch/'; A = B + 'r2/'; OUT = B + 'reel/v3/'; os.makedirs(OUT, exist_ok=True)
W = os.environ.get('GOAT_REEL_TMP', '/home/claude/goat4/reel/'); os.makedirs(W, exist_ok=True); CACHE = os.environ.get('GOAT_CACHE', '/home/claude/goat4/cache/')
F = R + 'scripts/social/tileprofile/fonts'; L = R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/'; HOL = R + 'scripts/covers/holiday/'
D = json.load(open(A + 'data.json')); M = {d['n']: d for d in D['mats']}; OMM = [M[n] for n in D['omm']]
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
VARIANT = arg('--variant', 'A'); CLIP = arg('--clip'); FPS = 30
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
cover = fu(R + 'assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg')
cards = []
for d in OMM:
    p = W + f'card{d["n"]:02d}.jpg'
    if not os.path.exists(p): Image.open(CACHE + f'c/{d["n"]:02d}.jpg').convert('RGB').resize((752, 940), Image.LANCZOS).save(p, quality=90)
    cards.append(fu(p))
mats = [fu(A + d['img']) for d in OMM]
SCR = [0, 3, 6, 11, 2, 5]   # real app screens, in show order: Year of the Goat, Chantilly, Flor de Oro, Jade, Heron, Eloise (all Oh My Mahjong)
screens = [fu(A + f'fym/screen-{i:02d}.jpg') for i in SCR]
chest = fu(A + 'p/chest-open.png'); drawers = [fu(A + f'p/drawer-{i}.png') for i in (1, 2, 3, 4)]
T_ = lambda k: fu(A + f't/{k}.png')
NAVY, PINK, PLUM, LILAC, GREEN, BIRCH, CREAM = '#054689', '#c8325f', '#75465e', '#887295', '#cdd7b8', '#b4733f', '#f6e9df'

# ---------- timeline ----------
NC = len(cards); CD = 0.40
MATCH_D = {'A': 1.0 + NC * CD + 0.9, 'B': 8.0, 'C': 1.0 + NC * CD + 0.9}[VARIANT]
SC = (('open', 2.6), ('faces', 4.0), ('backs', 3.4), ('chest', 3.0), ('heir', 3.2), ('mat', 3.2), ('field', 3.4), ('match', MATCH_D), ('cta', 5.2))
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
.stk{{position:absolute;font:92px/1 Hand;color:#fff;background:{PINK};padding:10px 34px 16px;border-radius:26px;box-shadow:0 12px 26px rgba(40,10,30,.35);white-space:nowrap}}'''
S = []
# 1. the opening frame = the reel cover (our purple panel + frame, Oh My Mahjong's logo large, the title never orphaned)
S.append(f'''<div class="sc" id="open"><img id="openbg" src="{split}" style="position:absolute;left:-924px;top:0;width:2928px;height:1920px;transform-origin:50% 50%">
<div style="position:absolute;left:87px;top:526px;width:906px;height:868px;background:rgba(117,70,94,.90)"></div>
<div style="position:absolute;left:87px;top:526px;width:906px;height:868px;background:url({HOL}frame3.png) center/100% 100%"></div>
<div style="position:absolute;left:87px;top:566px;width:906px;text-align:center;color:#fbf6ee">
<img src="{HOL}omm_white.png" style="height:232px;margin:0 auto">
<div style="font:700 30px Bit;letter-spacing:.3em;text-transform:uppercase;margin-top:30px;color:#f6dfe7">Meet the</div>
<div style="font:98px/1 Cap;margin-top:12px;white-space:nowrap;text-shadow:0 2px 8px rgba(0,0,0,.18)">Year of the Goat</div>
<div style="font:italic 600 60px/1 PF;margin-top:14px;color:#fbeaf0">Mahjong Tiles</div></div>
<img src="{HOL}ourlogo.png" style="position:absolute;left:260px;top:1178px;width:560px"><img src="{R}scripts/covers/tagbar_fym.png" style="position:absolute;left:350px;top:1276px;width:380px"></div>''')
# 2. the faces (4s): words up top with room under them, a clean straight edge, the faces fill the rest of the frame
S.append(f'''<div class="sc" id="faces" style="background:#fff"><div style="position:absolute;left:0;right:0;top:640px;bottom:0;overflow:hidden"><img id="facesimg" src="{faces}" style="position:absolute;left:0;top:0;width:2424px;height:1651px;transform-origin:0 0"></div>
<div style="position:absolute;left:0;right:0;top:0;height:640px;background:{PLUM}"></div><div style="position:absolute;left:0;right:0;top:640px;height:10px;background:#f4b9cc"></div>
<div class="tx" style="top:262px">{label('My type')}<div class="h a" style="color:#fff;font-size:70px;line-height:1.06;margin-top:22px">Someone who can handle<br>all <span style="color:#f4b9cc">52 shades</span> of me.</div>
<div class="q a" style="color:#f6dfe7;margin-top:18px;font-size:44px">52 Pantone colors, exquisite floral details</div></div></div>''')
# 3. the backs: a photo not used anywhere else in the reel; the camera starts on the tile face and tilts down to the dovetail joint
S.append(f'''<div class="sc" id="backs" style="background:#fff"><img id="sideimg" src="{side}" style="position:absolute;left:0;top:0;width:1680px;height:1820px;transform-origin:0 0">
<div style="position:absolute;left:0;right:0;top:0;height:596px;background:{BIRCH}"></div><div style="position:absolute;left:0;right:0;top:596px;height:10px;background:#f3d9bd"></div>
<div class="tx" style="top:266px"><div class="h a" style="color:#fff;font-size:80px">Birchwood backs,<br>a dovetail joint</div>
<div class="q a" style="color:#fff3e4;margin-top:20px;font-size:46px">These tiles seem to match everything.</div></div>
<div class="stk" id="stk1" style="left:262px;top:1424px;font-size:100px;transform-origin:50% 50%">super versatile</div></div>''')
# 4. the chest (her favourite frame): same green, the handles now see-through, everything a little higher
S.append(f'''<div class="sc" id="chest" style="background:{GREEN}"><div style="position:absolute;left:-200px;top:760px;width:1480px;height:1480px;border-radius:50%;background:#dbe3c9"></div>
<img id="chestimg" src="{chest}" style="position:absolute;left:60px;top:700px;width:960px;transform-origin:50% 80%;filter:drop-shadow(0 34px 34px rgba(60,70,30,.30))">
<div class="tx" style="top:262px">{label('Most likely to', PLUM, '#fff')}<div class="h a" style="color:{NAVY};font-size:74px;margin-top:22px">Show up with baggage:</div>
<div class="q a" style="color:{PLUM};font-size:50px;margin-top:14px;font-weight:600">a gorgeous lavender and gold<br>lacquered chest</div></div></div>''')
# 5. the heirloom line: calm. The four drawers settle one after another into a 2 x 2 and hold.
DP = [(40, 700), (550, 700), (40, 1250), (550, 1250)]
S.append(f'''<div class="sc" id="heir" style="background:#e7dff0">{''.join(f'<div class="dw" style="position:absolute;left:{x}px;top:{y}px;width:490px;height:520px;border-radius:30px;background:#f6f1fa"><img src="{d}" style="position:absolute;left:25px;top:16px;width:440px;height:488px;object-fit:contain"></div>' for d, (x, y) in zip(drawers, DP))}
<div style="position:absolute;left:0;right:0;top:0;height:620px;background:{LILAC}"></div>
<div class="tx" style="top:286px"><div class="q a" style="color:#f3e6f7;font-size:58px">Some dates bring flowers.</div><div class="h a" style="color:#fff;font-size:88px;margin-top:18px">This one brings<br>an heirloom.</div></div></div>''')
# 6. her own mat: the punchline under RELATIONSHIP STATUS, smaller words, more mat, a "soulmates" sticker
drop = ['joker-1', 'bam-1', 'flower-1', 'dragon-green', 'dot-7']
S.append(f'''<div class="sc" id="mat" style="background:#e9c9dc"><img id="matimg" src="{mat}" style="position:absolute;left:-90px;top:548px;width:1260px;height:1279px;transform-origin:50% 50%">
{''.join(f'<img class="tl" src="{T_(k)}" style="position:absolute;left:{70 + i * 192}px;top:1290px;width:172px;filter:drop-shadow(0 16px 14px rgba(40,20,60,.42))">' for i, k in enumerate(drop))}
<div style="position:absolute;left:0;right:0;top:0;height:536px;background:#d9577f"></div>
<div class="tx" style="top:262px">{label('Relationship status')}<div class="h a" style="color:#fff;font-size:66px;line-height:1.08;margin-top:22px">It&rsquo;s complicated.<br>I came with my own mat.</div></div>
<div class="stk" id="stk2" style="left:540px;top:640px;background:{NAVY};font-size:84px">soulmates {heart(62, '#f56c8c')}</div></div>''')
# 7. ...but I play the field: the whole frame is her Oh My Mahjong mats, current and retired, moving
def col(ms, x, i):
    cells = ''.join(f'<div style="width:344px;height:344px;margin-bottom:16px;border-radius:24px;background:url({m}) center/cover;box-shadow:0 8px 18px rgba(20,5,30,.35)"></div>' for m in ms * 2)
    return f'<div class="fcol" data-i="{i}" style="position:absolute;left:{x}px;top:0;will-change:transform">{cells}</div>'
S.append(f'''<div class="sc" id="field" style="background:{PLUM}">{col(mats[0:7], 8, 0)}{col(mats[7:14], 368, 1)}{col(mats[14:21], 728, 2)}
<div id="fplate" style="position:absolute;left:70px;right:70px;top:640px;background:rgba(117,70,94,.95);border-radius:44px;padding:54px 30px 58px;text-align:center;box-shadow:0 24px 60px rgba(20,5,30,.5)">
<div class="h" style="color:#fff;font-size:104px">&hellip;but I play<br>the field.</div><div class="q" style="color:#f4b9cc;font-size:46px;margin-top:22px;font-weight:600">20+ Oh My Mahjong mats,<br>current and retired</div></div></div>''')
# 8. the match cards, three versions
HEAD = f'<div id="mhead" style="position:absolute;left:0;right:0;top:262px;text-align:center"><div style="font:700 28px Bit;letter-spacing:.24em;text-transform:uppercase;color:{PINK}">Our favorite</div><div class="h" style="color:{NAVY};font-size:64px;margin-top:10px">Oh My Mahjong match cards</div></div>'
strip = '<div id="mstrip" style="position:absolute;left:0;top:1614px;display:flex;gap:14px;will-change:transform">' + ''.join(f'<div style="flex:none;width:290px;height:290px;border-radius:20px;background:url({m}) center/cover;box-shadow:0 6px 14px rgba(40,20,50,.22)"></div>' for m in mats * 2) + '</div>'
if VARIANT == 'A':
    S.append(f'''<div class="sc" id="match"><div id="mbg" style="position:absolute;inset:0"></div>{HEAD}
<div id="rail" style="position:absolute;left:0;top:470px;height:940px;will-change:transform">{''.join(f'<div class="rc" style="position:absolute;left:{i * 800}px;top:0;width:752px;height:940px;border-radius:26px;background:url({c}) center/cover;box-shadow:0 22px 50px rgba(40,20,50,.28),0 3px 10px rgba(40,20,50,.16)"></div>' for i, c in enumerate(cards))}</div>
<div id="mname" style="position:absolute;left:0;right:0;top:1448px;text-align:center;white-space:nowrap"><span id="mn" class="h" style="font-size:60px;color:{NAVY}"></span><span id="mr" style="font:700 24px Bit;letter-spacing:.14em;color:#fff;background:{PLUM};border-radius:99px;padding:7px 18px;margin-left:18px;vertical-align:10px">RETIRED MAT</span></div>{strip}</div>''')
elif VARIANT == 'B':
    def ccol(cs, x, i):
        return f'<div class="ccol" data-i="{i}" style="position:absolute;left:{x}px;top:0;will-change:transform">' + ''.join(f'<div style="width:500px;height:625px;margin-bottom:26px;border-radius:22px;background:url({c}) center/cover;box-shadow:0 14px 30px rgba(20,5,30,.4)"></div>' for c in cs * 2) + '</div>'
    S.append(f'''<div class="sc" id="match" style="background:{PLUM}"><div style="position:absolute;inset:-200px;transform:rotate(-5deg)">{ccol(cards[0::2], 222, 0)}{ccol(cards[1::2], 748, 1)}{ccol(cards[2::3] + cards[0:4], -304, 2)}{ccol(cards[1::3] + cards[5:9], 1274, 3)}</div>
<div style="position:absolute;left:90px;right:90px;top:262px;background:#fbf6ef;border-radius:40px;padding:30px 20px 34px;text-align:center;box-shadow:0 20px 50px rgba(20,5,30,.45)"><div style="font:700 28px Bit;letter-spacing:.24em;text-transform:uppercase;color:{PINK}">Our favorite</div><div class="h" style="color:{NAVY};font-size:60px;margin-top:8px">Oh My Mahjong<br>match cards</div></div></div>''')
else:
    S.append(f'''<div class="sc" id="match"><div id="mbg" style="position:absolute;inset:0"></div>{HEAD}
<div id="deck">{''.join(f'<div class="dc" style="position:absolute;left:144px;top:470px;width:792px;height:990px;border-radius:28px;background:url({c}) center/cover;box-shadow:0 22px 50px rgba(40,20,50,.28),0 3px 10px rgba(40,20,50,.16);transform-origin:50% 130%"><div class="st" style="position:absolute;right:36px;top:36px;width:170px;height:170px;border-radius:50%;background:#f56c8c;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(200,50,95,.45);opacity:0">{heart(100)}</div></div>' for c in cards)}</div>
<div id="cnt" style="position:absolute;left:0;right:0;top:1522px;text-align:center;font:700 44px Bit;color:{PINK}"></div>{strip}</div>''')
# 9. the CTA: Comment MATCH, 2 links: the album as a book of match cards + a phone running the real Find Your Mat-ch
PW, PH_ = 424, 874; K = PW / 1170.0
pill = lambda t: f'<span style="display:inline-block;background:{NAVY};color:#fff;font:700 33px Bit;padding:11px 24px;border-radius:99px;white-space:nowrap;box-shadow:0 8px 18px rgba(5,40,90,.25)">{t}</span>'
S.append(f"""<div class="sc" id="cta" style="background:{CREAM}"><div style="position:absolute;right:-260px;top:-240px;width:820px;height:820px;border-radius:50%;background:#f9dccf"></div><div style="position:absolute;left:-300px;bottom:-200px;width:980px;height:980px;border-radius:50%;background:#efdccd"></div>
<div class="tx" style="top:262px"><div class="a" style="display:inline-block;background:{PINK};color:#fff;font:700 84px Bit;padding:22px 60px;border-radius:99px;box-shadow:0 14px 30px rgba(200,50,95,.34)">Comment MATCH</div>
<div class="h a" style="color:{NAVY};font-size:64px;margin-top:26px">We&rsquo;ll send you 2 links.</div></div>
<div class="cl" style="position:absolute;left:20px;width:590px;top:590px;text-align:center">{pill('1 &nbsp;Our match album')}</div>
<div class="cl" style="position:absolute;left:600px;width:476px;top:590px;text-align:center">{pill('2 &nbsp;Find <i style="font:italic 600 35px PF">Your</i> Mat-ch&trade;')}</div>
<div id="book" style="position:absolute;left:26px;top:700px;width:600px;height:880px">
 {''.join(f'<div class="pg" style="position:absolute;left:14px;top:150px;width:548px;height:685px;border-radius:14px;background:url({cards[i]}) center/cover;box-shadow:0 10px 22px rgba(40,20,50,.28);transform-origin:50% 50%"></div>' for i in (3, 2, 1))}
 <div style="position:absolute;left:0;top:140px;width:14px;height:716px;border-radius:8px 0 0 8px;background:#5d3549"></div>
 <div id="bcover" style="position:absolute;left:8px;top:140px;width:573px;height:716px;border-radius:6px 20px 20px 6px;background:url({cover}) center/cover;clip-path:polygon(0 0,calc(100% - 150px) 0,100% 150px,100% 100%,0 100%);filter:drop-shadow(0 18px 26px rgba(40,20,50,.35))"><div style="position:absolute;left:0;top:0;bottom:0;width:26px;background:linear-gradient(90deg,rgba(0,0,0,.30),rgba(0,0,0,0))"></div></div>
 <div style="position:absolute;left:{8 + 573 - 150}px;top:140px;width:150px;height:150px;background:linear-gradient(225deg,rgba(255,255,255,0) 50%,#efe3d6 50%,#fbf6ef 78%);border-bottom-left-radius:18px;filter:drop-shadow(-6px 8px 8px rgba(40,20,50,.28))"></div></div>
<div id="ph" style="position:absolute;left:626px;top:694px;width:{PW}px;height:{PH_}px;border-radius:60px;background:#fff;box-shadow:0 0 0 4px #d6d8df,0 0 0 15px #fff,0 0 0 18px #cfd2da,0 40px 70px rgba(30,20,60,.40)">
 <div style="position:absolute;inset:0;border-radius:60px;overflow:hidden;background:#fff">{''.join(f'<div class="scr" style="position:absolute;inset:0;background:url({s}) top center/100% auto no-repeat"></div>' for s in screens)}
 <div id="fly" style="position:absolute;left:{36*K}px;top:{150*K}px;width:{1098*K}px;height:{1266*K}px;border-radius:{60*K}px;overflow:hidden;box-shadow:0 10px 24px rgba(30,20,60,.3);transform-origin:50% 120%"><div id="flyi" style="position:absolute;left:{-36*K}px;top:{-150*K}px;width:{PW}px;height:{PH_}px;background-size:100% auto;background-repeat:no-repeat"></div>
 <div id="fst" style="position:absolute;right:20px;top:20px;width:120px;height:120px;border-radius:50%;background:#f56c8c;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(200,50,95,.45)">{heart(72)}</div></div></div>
 <div style="position:absolute;left:50%;top:13px;width:128px;height:32px;margin-left:-64px;border-radius:99px;background:#16171c"></div></div></div>""")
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
   pop($('#stk1'),u-1.9,-5+Math.sin(Math.max(0,u-2.3)*5)*1.6)}
  if(k=='chest'){const q=back(u/.7);$('#chestimg').style.transform='translateY('+(1-q)*420+'px) scale('+lerp(.9,1,q)*lerp(1,1.04,p)+')';txt(k,u,.1,.3)}
  if(k=='heir'){$$('#heir .dw').forEach((c,i)=>{const v=(u-.25-i*.3)/.5,q=eo(v);c.style.opacity=cl(v*2.2);c.style.transform='translateY('+(1-q)*46+'px) scale('+lerp(.96,1,q)+')'});txt(k,u,.1,.45)}
  if(k=='mat'){$('#matimg').style.transform='rotate('+lerp(-3,0,eo(p))+'deg) scale('+lerp(1.12,1.0,eo(p))+')';$$('#mat .tl').forEach((im,i)=>{const v=(u-.7-i*.12)/.42,q=back(v);im.style.opacity=cl(v*4);im.style.transform='translateY('+(1-q)*-240+'px) rotate('+lerp([-14,9,-6,12,-9][i],[-4,3,-1,2,-3][i],q)+'deg)'});txt(k,u,.1,.4);pop($('#stk2'),u-1.5,5)}
  if(k=='field'){$$('#field .fcol').forEach(c=>{const i=+c.dataset.i,P=360*7,sp=150;let y=((u+1.3)*sp+i*230)%%P;c.style.transform='translateY('+((i%%2)?(y-P):(-y))+'px)'});const q=back((u-.25)/.5);$('#fplate').style.opacity=cl((u-.25)*6);$('#fplate').style.transform='scale('+lerp(.8,1,q)+')'}
  if(k=='match'){const hp=eo(u/.4);const mh=$('#mhead');if(mh){mh.style.opacity=hp;mh.style.transform='translateY('+(1-hp)*30+'px)'}
   const ms=$('#mstrip');if(ms){ms.style.transform='translateX('+(-((u*70)%%(304*NC)))+'px)'}
   if(VAR=='A'){const x=cl((u-.75)/CD,0,NC-1),i=Math.min(NC-1,Math.round(x));const xe=Math.floor(x)+eio(x-Math.floor(x));const inq=eo(u/.6);
    $('#rail').style.transform='translateX('+(164-xe*800+(1-inq)*900)+'px)';$$('#rail .rc').forEach((c,j)=>{const dd=Math.abs(j-xe);c.style.transform='scale('+lerp(1,.9,cl(dd))+')';c.style.opacity=lerp(1,.72,cl(dd))});
    $('#mn').textContent=NAMES[i];$('#mr').style.display=RET[i]?'inline':'none';$('#mname').style.opacity=cl((u-.4)*4);
    const fl=Math.floor(x),fr=x-fl;$('#mbg').style.background=mix(TINTS[fl],TINTS[Math.min(NC-1,fl+1)],fr)}
   if(VAR=='B'){$$('#match .ccol').forEach(c=>{const i=+c.dataset.i,n=c.children.length/2,P=651*n,sp=170;let y=((u+2)*sp+i*210)%%P;c.style.transform='translateY('+((i%%2)?(y-P):(-y))+'px)'})}
   if(VAR=='C'){const x=cl((u-.75)/CD,0,NC-1),i=Math.floor(x),fr=x-i;$('#mbg').style.background=mix(TINTS[i],TINTS[Math.min(NC-1,i+1)],fr);
    $$('#deck .dc').forEach((c,j)=>{const st=c.querySelector('.st');if(j<i){c.style.display='none';return}if(j>i+2){c.style.display='none';return}c.style.display='block';c.style.zIndex=100-j;
     if(j==i&&i<NC-1){const q=eio(cl((fr-.35)/.65));st.style.opacity=cl(fr*6);st.style.transform='scale('+lerp(.5,1,back(fr/.3))+')';c.style.transform='translateX('+q*1250+'px) rotate('+q*22+'deg)';c.style.opacity=1}
     else{const dep=j-i-(i<NC-1?eio(cl((fr-.35)/.65)):0);st.style.opacity=0;c.style.transform='translateY('+dep*22+'px) scale('+(1-dep*.045)+')';c.style.opacity=1}});
    $('#cnt').innerHTML='&hearts; '+Math.min(NC,i+1)+' matched &nbsp;&middot;&nbsp; '+NAMES[i]}}
  if(k=='cta'){txt(k,u,.08,.3);const bq=back((u-.4)/.6);$('#book').style.opacity=cl((u-.4)*5);$('#book').style.transform='translateY('+(1-bq)*160+'px) rotate(-3deg)';
   $$('#book .pg').forEach((c,i)=>{const s=back((u-1.0-i*.14)/.7);c.style.transform='translate('+s*[44,30,14][i]+'px,'+(-s*[118,80,40][i])+'px) rotate('+s*[7,4.5,2][i]+'deg)'});
   const pq=back((u-.6)/.6);$('#ph').style.opacity=cl((u-.6)*5);$('#ph').style.transform='translateY('+(1-pq)*180+'px) rotate(3deg)';$$('#cta .cl').forEach((c,i)=>{c.style.opacity=cl((u-1.2-i*.2)*5)});
   // real Find Your Mat-ch screens: the mat card flies right with a heart, the next mat is already under it; the phone never moves
   const s0=1.5,sd=.86,n=cl(Math.floor((u-s0)/sd),-1,SCRN-2),fr=n<0?0:cl(((u-s0)-n*sd)/sd),cur=Math.max(0,n+(n<0?0:0)),sw=n>=0?eio(cl((fr-.42)/.5)):0;
   const showing=n<0?0:n, next=Math.min(SCRN-1,showing+1);
   $$('#cta .scr').forEach((s,j)=>{s.style.display=(n<0?j==0:j==next)?'block':'none'});
   const fly=$('#fly');$('#flyi').style.backgroundImage=getComputedStyle($$('#cta .scr')[showing]).backgroundImage;
   if(n<0){fly.style.display='none'}else{fly.style.display=sw>=1?'none':'block';fly.style.transform='translateX('+sw*620+'px) rotate('+sw*20+'deg)';$('#fst').style.opacity=cl((fr-.2)*7);$('#fst').style.transform='scale('+lerp(.4,1,back((fr-.2)/.25))+')'}
   if(n>=0&&sw>=1){$$('#cta .scr').forEach((s,j)=>{s.style.display=j==next?'block':'none'})}
  }
 }}''' % (json.dumps(T), json.dumps([d['mat'] for d in OMM]), json.dumps([d['retired'] for d in OMM]),
          json.dumps(['#%02x%02x%02x' % tuple(int(int(d['col'][i:i + 2], 16) * .30 + v * .70) for i, v in ((1, 250), (3, 244), (5, 238))) for d in OMM]), NC, CD, json.dumps(VARIANT), len(screens))
PAGE = f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(S)}<script>{JS}</script></body></html>'
open(W + 'reel.html', 'w').write(PAGE)
stills = [float(x) for x in arg('--stills').split(',')] if arg('--stills') else None
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + W + 'reel.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
    for uu in [split, faces, side, mat, chest] + cards + mats + screens + drawers: pg.evaluate('u=>{const i=new Image();i.src=u;return i.decode().catch(()=>0)}', uu)
    if stills is not None:
        sd = W + f'stills{VARIANT}/'; os.makedirs(sd, exist_ok=True)
        for s in stills: pg.evaluate('t=>render(t)', s); pg.screenshot(path=f'{sd}{s:06.2f}.jpg', type='jpeg', quality=86)
        b.close(); print(sd, json.dumps(T)); sys.exit()
    name = f'match-cards-{VARIANT}.mp4' if CLIP else 'body.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22' if CLIP else '17', '-movflags', '+faststart', (OUT if CLIP else W) + name], stdin=subprocess.PIPE)
    for f in range(round(BODY * FPS)):
        pg.evaluate('t=>render(t)', f / FPS); ff.stdin.write(pg.screenshot(type='jpeg', quality=95))
        if f == 0 and not CLIP: pg.screenshot(path=OUT + 'cover.jpg', type='jpeg', quality=94)
    ff.stdin.close(); assert ff.wait() == 0; b.close()
if CLIP: print(OUT + name); sys.exit()
# the approved animated end card, untouched: the same file the approved v2 reel ends on (set_endcard.py, Year of the Goat line)
END = B + 'reel/v2/endcard.mp4'; assert os.path.exists(END), 'approved end card missing'
open(W + 'l.txt', 'w').write(f"file '{W}body.mp4'\nfile '{END}'\n")
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + 'l.txt', '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', OUT + f'{KEY}-reel.mp4'])
os.remove(W + 'body.mp4')
dur = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT + f'{KEY}-reel.mp4']).decode().strip()
json.dump({'scenes': T, 'body_s': BODY, 'total_s': float(dur), 'match_cards_version': VARIANT, 'end_card': 'reel/v2/endcard.mp4 (approved, untouched)', 'omm_cards_in_her_order': [d['mat'] for d in OMM], 'fym_screens': [D['fym'][i]['mat'] for i in SCR]}, open(OUT + 'timeline.json', 'w'), indent=1)
print(OUT + f'{KEY}-reel.mp4', dur, 's')
