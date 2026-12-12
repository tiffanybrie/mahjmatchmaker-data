#!/usr/bin/env python3
"""Year of the Goat launch reel, v10.2 = v10.1 with ONLY her 9:18-9:23pm notes: (a) no "Match NN of 10" numbers or cover count, mat name only; (b) the holiday card (Merriment) out; (c) the flip ENDS at 45.0 s where the music changes (Find Your Mat-ch starts at 45.0 s), as many 3-beat pages as land on the Glamorous beat before it (9); (d) the end-card line fix: the thin dark line under the end-card button is gone. It was the bottom edge + shadow of the approved card's old outlined COMMENT MATCH pill (y 1055-1079), which ran 11 px past the old cut at y 1068. Now every row above the first logo row (found per frame) is the clean ground. v10.1 = v10 (reel_v10.py) with ONLY two changes (Tiffany Dec 11 8:40pm): (1) the album flip has every current-mat OMM card (10) and its page turns land on the beats of Glamorous (131 BPM, grid from reel 0:00); (2) the Find Your Mat-ch part is bigger: one-line headline on the background, the phone fills y 320-1600 with camera push-ins (holiday intro v5 / Sadie Jane v7 "bigger phone pushed up"), bigger sticker cards. v10 docstring: v10 = v9 with ONLY the Final-build list (docs/social/year-of-the-goat-feedback-dec10.md, Tiffany Dec 11
7:45-8:05pm). Everything else is v9 (reel_v9.py) untouched. Changes, each in the locked list (reel/v10/LOCKED-LIST.md):
 0/1. chest push-in restored from v5.2 (reel_v5.py: the continuous scale across the hold on the chest, origin 50% 80%; v6-v9 lost it)
 2. match-card headline restyled in brand type (heart label + Caprasimo navy + Playfair italic pink)
 3. CTA rebuilt in the Christmas-style reel's end layout (stack on top, moving wall below); ONE Comment MATCH button = her Round 2 PAIR
    pill, the exact live CSS from site/livepatch/rainbow-dec11/rainbow-layer.css (section 2. BUTTONS), drawn at 3.2x (vector, crisp)
 4. depth: the CTA wall is two rows of BIG match cards (360 x 450) moving, never one small card
 5. end card: the approved v2 end card's motion and timing (measured frame by frame from reel/v2/endcard.mp4) re-applied to the new
    branding: "ribbon becomes tiles" main logo (R5 lockups), tightened Find Your Mat-ch with pink italic Your, Pair-pill code button,
    the old outlined Comment MATCH button removed; the partner logo wall is the approved footage
 6. grids: 2x2 grids of real album match cards whose OMM mat is CURRENT on ohmymahjong.com (checked live at build: mat-check.json)
 7. 30fps native 1080x1920, H.264 CRF 17 veryfast, one encode
Usage: python3 scripts/social/goat_r2/reel_v10.py [--stills t1,t2,..]  -> assets/social/year-of-the-goat-launch/reel/v10/"""
import os, sys, json, subprocess, html as H
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; B = R + f'assets/social/{KEY}-launch/'; A = B + 'r2/'; OUT = B + 'reel/v10.2/'; os.makedirs(OUT, exist_ok=True)
W = os.environ.get('GOAT_REEL_TMP', '/home/claude/goat102/reel/'); os.makedirs(W, exist_ok=True); CACHE = os.environ.get('GOAT_CACHE', '/home/claude/goat4/cache/')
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
FYM3 = json.load(open(A + 'fym3/meta.json'))['screens']; FYM7 = json.load(open(A + 'fym7/meta.json'))['screens']; FYM3[1] = FYM7[0]; FYM3[4] = FYM7[1]   # v7: Anastasia + OMM Pink Quartz, Jade + OMM Hot Pink (live 1.25.20)
#   # fym_capture_r3.py: real app screens, only mats IN her album (Goat, Anastasia, Flor de Oro, Chantilly, Jade), racks that CONTRAST with each mat (the Goat mat keeps her lilac pick). Heron is never shown.
assert all(x['mat'] in {d['mat'] for d in OMM} for x in FYM3), 'a phone screen shows a mat that is not in the album'
screens = [fu(A + x['img']) for x in FYM3]
chest = fu(A + 'p/chest-open.png'); drawers = []
T_ = lambda k: fu(A + f't/{k}.png')
NAVY, PINK, PLUM, LILAC, GREEN, BIRCH, CREAM = '#1f3a6b', '#1f3a6b', '#75465e', '#887295', '#cdd7b8', '#b4733f', '#fdf8f3'   # v7: NAVY = ink #1f3a6b; PINK (flame pink text) -> ink; ground = warm off-white
BTN, YOUR = '#054689', '#d6608c'
RB = 'linear-gradient(90deg,#e5534b 0 8.334%,#f28a6a 8.334% 16.667%,#f5a03d 16.667% 25%,#f4cd4b 25% 33.334%,#b9cf5c 33.334% 41.667%,#57b06f 41.667% 50%,#2fb0a2 50% 58.334%,#5fb4e6 58.334% 66.667%,#2f6fc4 66.667% 75%,#7f6bcb 75% 83.334%,#c67cc4 83.334% 91.667%,#f56c8c 91.667% 100%)'   # site rainbow chips, solid blocks
PEACH, DGREEN = '#f8cfba', '#56753f'
# v5 (Tiffany 11:45pm): the ACTUAL colours of Oh My Mahjong's open-chest photo (03-Tile_Yoga_Top.jpg), sampled by hue range, lit pixels' median:
# chest lacquer LILAC #d5c0d3 (all-pixel median #bba6bb), lid lining CORAL #de9d96 (median #bc786f); jade tray green #72a69e is from the drawer photo (04).
# Light grounds get DARK text (aubergine, a deep shade of her plum face colour); the lilac is never darkened.
CLILAC, CORAL, AUB, DCORAL = '#d5c0d3', '#de9d96', '#4b2a45', '#b9544a'

# ---------- timeline ----------
NC = len(cards); CD = 0.40
BPM = 131.0; BEAT = 60 / BPM   # Glamorous (Fergie ft. Ludacris), ~131 BPM (karaoke-version.com tempo listing)
COVH, PD, FL = 4 * BEAT, 3 * BEAT, BEAT   # v10.1: cover held one bar, each page 3 beats, each turn one beat: it starts on a beat and LANDS on the next beat
NBOOK = 9   # v10.2: her album order without Merriment; 9 pages land on the beat before 45.0 s
_M0 = 2.6 + 6.4 + 5.2 + 6.2 + 4.6 + 4.6   # match scene start (29.6 s), unchanged scenes before it
import math; PRE = round(math.ceil((_M0 + 0.3 + COVH) / BEAT) * BEAT - _M0 - COVH, 4)   # entrance time chosen so every landing sits on the song's beat grid (beat 0 = reel 0:00)
SWITCH = 45.0   # v10.2: the music changes at 45 s; Find Your Mat-ch starts exactly here
MATCH_D = round(SWITCH - _M0, 3)
assert _M0 + PRE + COVH + NBOOK * PD <= SWITCH + 1e-6, 'the last page would not get its 3 beats before 45.0 s'
PUSH = 1.08   # (1) chest push-in: v5.2's continuous scale across the hold (was 1.04 over 4.6s); the hold is now 6.2s, so 1.08 to read clearly
SC = (('open', 2.6), ('faces', 6.4), ('backs', 5.2), ('chest', 6.2), ('mat', 4.6), ('field', 4.6), ('match', MATCH_D), ('cta', 8.4), ('mk', 4.6))   # v10: cta = B5 + B1 (the app), mk = B3 (stickers & match cards) + the one Comment MATCH   # v8: reading time 1.2s + 0.3s/word per text block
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
<div id="chestimg" style="position:absolute;left:115px;top:{CT}px;width:850px;height:1002px;transform-origin:50% 80%"><img class="cb" src="{chest}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 34px 34px rgba(60,70,30,.30))"></div>
<div class="tx" style="top:176px">{label('Most likely to', '#fff', PINK)}<div class="h a" style="color:{NAVY};font-size:74px;margin-top:22px">Show up with baggage:</div>
<div class="q a" style="color:#5a4a7a;font-size:50px;margin-top:14px;font-weight:600">a gorgeous lavender and gold<br>lacquered chest</div></div></div>'''.replace('%(ct)s', str(CT)))
# 5. (v6) the heirloom scene is gone: the baggage frame blinks through the drawer photos instead
# 6. her own mat: the punchline under RELATIONSHIP STATUS, smaller words, more mat, a "soulmates" sticker
drop = ['joker-1', 'bam-1', 'flower-1', 'dragon-green', 'dot-7']
S.append(f'''<div class="sc" id="mat" style="background:#fdf8f3"><img id="matimg" src="{mat}" style="position:absolute;left:-90px;top:464px;width:1260px;height:1279px;transform-origin:50% 50%">
{''.join(f'<img class="tl" src="{T_(k)}" style="position:absolute;left:{70 + i * 192}px;top:1206px;width:172px;filter:drop-shadow(0 16px 14px rgba(40,20,60,.42))">' for i, k in enumerate(drop))}
<div style="position:absolute;left:0;right:0;top:0;height:452px;background:#fdf8f3"></div>
<div class="tx" style="top:176px">{label('Relationship status')}<div class="h a" style="color:{NAVY};font-size:66px;line-height:1.08;margin-top:22px">It&rsquo;s complicated.<br>I came with my own mat&hellip;</div></div>
<div class="stk" id="stk2" style="left:610px;top:560px;transform-origin:50% 50%">soulmates {heart(44, '#f56c8c')}</div></div>''')
# 7. ...but I play the field: the whole frame is her Oh My Mahjong mats, current and retired, moving
def col(ms, x, i):
    cells = ''.join(f'<div style="width:344px;height:344px;margin-bottom:16px;border-radius:24px;background:url({m}) center/cover;box-shadow:0 6px 16px rgba(40,30,60,.20)"></div>' for m in ms * 2)
    return f'<div class="fcol" data-i="{i}" style="position:absolute;left:{x}px;top:0;will-change:transform">{cells}</div>'
S.append(f'''<div class="sc" id="field" style="background:#fff">{col(mats[0:7], 8, 0)}{col(mats[7:14], 368, 1)}{col(mats[14:21], 728, 2)}
<div id="fplate" style="position:absolute;left:60px;right:60px;top:150px;background:rgba(255,255,255,.97);border-radius:44px;padding:44px 26px 46px;text-align:center;box-shadow:0 18px 50px rgba(40,30,60,.26)">
<div class="h" style="color:{NAVY};font-size:88px">&hellip;but I like to<br>play the field.</div><div class="q" style="color:{PINK};font-size:44px;margin-top:20px;font-weight:600">20+ Oh My Mahjong mats,<br>current and retired</div></div></div>''')
# 8. (v8) the match cards: 9 of her top OMM cards, 3 per frame (2 + 1, centred), big, on the soft neutral ground with a subtle shadow

# ---------- (6) live check: every mat on a grid / wall card must be sold NOW on ohmymahjong.com ----------
import urllib.request
def omm_products():
    ps = []
    for page in range(1, 6):
        rq = urllib.request.Request(f'https://www.ohmymahjong.com/products.json?limit=250&page={page}', headers={'User-Agent': 'Mozilla/5.0'})
        got = json.load(urllib.request.urlopen(rq, timeout=40))['products']
        if not got: break
        ps += got
    return ps
PS = omm_products(); assert len(PS) > 100, 'store read failed'
BANNED = {'Grand Bloom', 'Vivara', 'Larkspur', 'Year of the Horse', 'Vivienne'}
def live(mat):
    if mat == 'Year of the Goat':   # sold as part of the Year of the Goat Collection (tiles + chest + the coordinating mat; the mat ships right away)
        hits = [x for x in PS if x['handle'] == 'year-of-the-goat-collection' and 'coordinating mat' in x['body_html']]
    else:
        hits = [x for x in PS if x.get('product_type') == 'Mahjong Mat' and x['title'].lower().startswith(mat.lower() + ' mat')]
    ok = [x for x in hits if any(v['available'] for v in x['variants'])]
    return (ok[0]['handle'] if ok else (hits[0]['handle'] if hits else None)), bool(ok)
BYN = {d['n']: d for d in D['mats']}
CHECK = []
for d in D['mats']:
    if d['brand'] != 'Oh My Mahjong': continue
    h, ok = live(d['mat']); CHECK.append({'card': d['n'], 'mat': d['mat'], 'handle': h, 'available': ok, 'banned_by_her': d['mat'] in BANNED})
CUR = [c['card'] for c in CHECK if c['available'] and not c['banned_by_her']]
FRAMES = ((1, 4, 3, 10, 2, 8, 16, 7, 9),)   # the album-flip pages (section 8 below)
WALL = ()
assert all(n in CUR for f in FRAMES + WALL for n in f), ('a card shows a mat that is not sold now', [n for f in FRAMES + WALL for n in f if n not in CUR])
json.dump({'checked': __import__('datetime').datetime.now().astimezone().isoformat(timespec='minutes'), 'source': 'https://www.ohmymahjong.com/products.json?limit=250 (paginated)',
           'rule': 'mat exists in the store with at least one variant available; Grand Bloom, Vivara, Larkspur, Year of the Horse, Vivienne excluded by her',
           'used_in_reel': sorted({n for f in FRAMES + WALL for n in f}), 'omm_album_cards': CHECK}, open(OUT + 'mat-check.json', 'w'), indent=1)
cardn = {}
for n in sorted({n for f in FRAMES + WALL for n in f}):
    p = W + f'cardn{n:02d}.jpg'
    if not os.path.exists(p): Image.open(CACHE + f'c/{n:02d}.jpg').convert('RGB').resize((752, 940), Image.LANCZOS).save(p, quality=92)   # source 864 x 1080, only ever shown smaller
    cardn[n] = fu(p)
GROUND = '#faf9f7'; NAV2 = '#1d4584'   # new-brand ground and navy (BRAND-SUITE-FEEDBACK 81) for the rebuilt CTA
# 8. (v10, Tiffany 8:15pm) our favorite OMM matches shown the LOCKED ALBUM TEMPLATE way (assets/social/templates/album-reel-TEMPLATE-rackin-rudolph-album-flip-nov19.mp4):
#    the album COVER page first, then each real album match card BIG (native 864 x 1080, never upscaled), one per page, turning like a book page,
#    "Match 01 of 08" in Caprasimo on the page, the mat name in Playfair italic under it. Only cards whose OMM mat is sold now (mat-check.json).
BOOK = (1, 4, 3, 10, 2, 8, 16, 7, 9)   # v10.2: Merriment (62, the holiday card) removed   # v10's 8, then the next in her album order whose mat is sold now: Capri (7), Garden Party (9). No other OMM card in the album passes the live check (mat-check.json)
assert len(BOOK) == NBOOK
FRAMES = (BOOK,)
CWW, CWG = 0, 0
cardp = {}
for n in BOOK: cardp[n] = fu(CACHE + f'c/{n:02d}.jpg')   # the album card file itself, 864 x 1080, shown at 864 x 1080
PGW, PGH, PGX, PGY = 960, 1240, 60, 300   # v10.2: no number header, page 1240 tall, centred where it was (y 300-1540)   # page panel: x 60-1020, y 262-1582 (clear of the link sticker zone y 1620-1740)
def page(img, head, cap, i):
    return (f'<div class="pg" style="position:absolute;left:0;top:0;width:{PGW}px;height:{PGH}px;border-radius:26px;background:#fff;transform-origin:0 50%;backface-visibility:hidden;'
            f'box-shadow:0 26px 60px rgba(40,50,80,.20),0 4px 12px rgba(40,50,80,.10);z-index:{100 - i}">'
            f'<div style="position:absolute;left:48px;top:48px;width:864px;height:1080px;border-radius:10px;background:url({img}) center/864px 1080px no-repeat"></div>'
            f'<div style="position:absolute;left:0;right:0;top:1150px;text-align:center;font:italic 600 50px/1.2 PF;color:{NAV2};white-space:nowrap">{cap}</div>'
            f'<div class="shade" style="position:absolute;inset:0;border-radius:26px;background:#1d2a44;opacity:0;pointer-events:none"></div></div>')
PAGES = [page(rcover, f'{len(BOOK)} Oh My Mahjong matches', '<span style="color:' + YOUR + '">our favorites</span>, with rack picks', 0)]
PAGES += [page(cardp[n], f'Match {i + 1:02d} of {len(BOOK):02d}', BYN[n]['mat'] + ' mat', i + 1) for i, n in enumerate(BOOK)]
S.append(f'''<div class="sc" id="match" style="background:#f1f0ee"><div id="book" style="position:absolute;left:{PGX}px;top:{PGY}px;width:{PGW}px;height:{PGH}px;perspective:2600px;transform-origin:50% 50%">{''.join(PAGES)}</div></div>''')
# 9. (v10) the clear switch to Find Your Mat-ch (template: "Now you're the matchmaker." on the background), the real app in the white phone
#    (the v9 captures: Table / Up close / Aerial, then two real swipes with OMM racks), and ONE Comment MATCH button = her Pair pill
PAIR = ('display:inline-block;background:' + RB + ' left bottom/100% 5px no-repeat,#1d4584;background-color:#1d4584;color:#fff;border:0;'
        'border-radius:9px 999px 999px 9px;padding:14px 32px 19px 28px;font:700 17px/1.2 Bit;white-space:nowrap;box-shadow:0 6px 16px rgba(29,69,132,.18)')   # = rainbow-layer.css "2. BUTTONS" (--rb-chips is RB, same 12 blocks)
VIEWS = [fu(A + f'fym8/view-{m}.jpg') for m in ('table', 'close', 'aerial')]
SCR = VIEWS + [screens[1], screens[4]]
PW, PH_ = 700, 1441; K = PW / 1170.0; PL = (1080 - PW) // 2; PT = 22   # v10.1 B1: the phone fills the camera window y 320-1600 (link zone clear), then pushes in to 1.24x on the mat (window crops it)
S.append(f"""<div class="sc" id="cta" style="background:{GROUND}">
<div class="tx" style="top:206px"><div class="h a" style="color:{NAV2};font-size:68px;line-height:1.1;white-space:nowrap">Now you&rsquo;re the matchmaker.</div></div>
<div id="win" style="position:absolute;left:0;right:0;top:320px;height:1280px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 calc(100% - 70px),transparent)">
<div id="ph" style="position:absolute;left:{PL}px;top:{PT}px;width:{PW}px;height:{PH_}px;border-radius:60px;background:#fff;box-shadow:0 0 0 4px #d6d8df,0 0 0 15px #fff,0 0 0 18px #cfd2da,0 30px 60px rgba(30,20,60,.26);transform-origin:50% 31%">
 <div style="position:absolute;inset:0;border-radius:60px;overflow:hidden;background:#fff">{''.join(f'<div class="scr" style="position:absolute;inset:0;background:#fff url({s}) center 46px/100% auto no-repeat"></div>' for s in SCR)}
 <div id="fly" style="position:absolute;left:{36*K}px;top:{150*K + 46}px;width:{1098*K}px;height:{1266*K}px;border-radius:{60*K}px;overflow:hidden;box-shadow:0 10px 24px rgba(30,20,60,.3);transform-origin:50% 120%;z-index:5"><div id="flyi" style="position:absolute;left:{-36*K}px;top:{-150*K - 46}px;background-position:0 46px;width:{PW}px;height:{PH_}px;background-size:100% auto;background-repeat:no-repeat"></div>
 <div id="fst" style="position:absolute;right:18px;top:18px;width:104px;height:104px;border-radius:50%;background:#f56c8c;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(200,50,95,.45)">{heart(62)}</div></div></div>
 <div style="position:absolute;left:50%;top:13px;width:124px;height:30px;margin-left:-62px;border-radius:99px;background:#16171c;z-index:6"></div></div></div>
</div>""")
CBOT = '''<div id="cbot" style="position:absolute;left:0;right:0;top:1372px;text-align:center"><span id="pair" style="{PAIR};zoom:2.5">Comment MATCH</span>
<div style="font:italic 600 38px/1.2 PF;color:{NAV2};margin-top:14px">we&rsquo;ll send you the album &amp; Find <span style="color:{YOUR}">Your</span> Mat-ch</div></div>'''.replace('{PAIR}', PAIR).replace('{NAV2}', NAV2).replace('{YOUR}', YOUR)
# 10. (v10) B3 "Make stickers & match cards": the header stays, one of each real Find Your Mat-ch card style (her app's own exports, Goat tiles
#     on the Year of the Goat mat: the match card and the table-view sticker), then the ONE Comment MATCH (her Pair pill)
STK = [fu(A + 'fym/card-goat.jpg'), fu(A + 'fym/tv-goat.jpg')]   # 810 x 1440 and 1200 x 1200, shown smaller (never upscaled)
S.append(f"""<div class="sc" id="mk" style="background:{GROUND}">
<div class="tx" style="top:226px"><div class="h a" style="color:{NAV2};font-size:84px;line-height:1.04">Make stickers<br><span style="font:italic 600 74px PF;color:{YOUR}">&amp; match cards</span></div></div>
<div class="sk" style="position:absolute;left:40px;top:430px;width:504px;height:896px;border-radius:18px;background:url({STK[0]}) center/cover;box-shadow:0 22px 50px rgba(40,50,80,.22)"></div>
<div class="sk" style="position:absolute;left:524px;top:610px;width:530px;height:530px;border-radius:18px;background:url({STK[1]}) center/cover;box-shadow:0 22px 50px rgba(40,50,80,.22)"></div>
{CBOT}</div>""".replace('{CBOT}', CBOT))
S = [s for s in S if any(f'id="{k}"' in s for k in T)]

JS = '''const T=%s,NAMES=%s,RET=%s,TINTS=%s,NC=%d,CD=%s,VAR=%s,SCRN=%d,PUSH=%s,COVH=%s,PD=%s,FL=%s,PRE=%s;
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
  if(k=='chest'){const q=back(u/.7);$('#chestimg').style.transform='translateY('+(1-q)*420+'px) scale('+lerp(.9,1,q)*lerp(1,PUSH,p)+')';txt(k,u,.1,.3)}
  if(k=='mat'){$('#matimg').style.transform='rotate('+lerp(-3,0,eo(p))+'deg) scale('+lerp(1.12,1.0,eo(p))+')';$$('#mat .tl').forEach((im,i)=>{const v=(u-.7-i*.12)/.42,q=back(v);im.style.opacity=cl(v*4);im.style.transform='translateY('+(1-q)*-240+'px) rotate('+lerp([-14,9,-6,12,-9][i],[-4,3,-1,2,-3][i],q)+'deg)'});txt(k,u,.1,.4);pop($('#stk2'),u-1.5,0)}
  if(k=='field'){$$('#field .fcol').forEach(c=>{const i=+c.dataset.i,P=360*7,sp=150;let y=((u+1.3)*sp+i*230)%%P;c.style.transform='translateY('+((i%%2)?(y-P):(-y))+'px)'});const q=back((u-.25)/.5);$('#fplate').style.opacity=cl((u-.25)*6);$('#fplate').style.transform='scale('+lerp(.8,1,q)+')'}
  if(k=='match'){const x=u-PRE,P=$$('#match .pg'),n=P.length,bq=eo(u/.6);$('#book').style.opacity=cl(u*5);
   $('#book').style.transform='translateY('+((1-bq)*110).toFixed(2)+'px) scale('+(lerp(1,1.035,p)).toFixed(4)+')';   // the book rises in, then a slow push the whole time
   P.forEach((g,i)=>{const t0=COVH+i*PD-FL,f=i<n-1?eio(cl((x-t0)/FL)):0;g.style.display=(i<n-1&&x>=t0+FL)?'none':'block';
    g.style.transform='rotateY('+(-f*96).toFixed(2)+'deg)';g.querySelector('.shade').style.opacity=(f*.28).toFixed(3)})}
  if(k=='mk'){txt(k,u,.08,.3);$$('#mk .sk').forEach((c,i)=>{const q=back((u-.45-i*.5)/.55);c.style.opacity=cl((u-.45-i*.5)*5);c.style.transform='translateY('+((1-q)*140).toFixed(2)+'px) rotate('+[-4,4][i]+'deg) scale('+lerp(1,1.03,p).toFixed(4)+')'});
   const bq=back((u-1.6)/.5);$('#cbot').style.opacity=cl((u-1.6)*5);$('#pair').style.transform='scale('+lerp(.6,1,bq)+')'}
  if(k=='cta'){txt(k,u,.08,.3);
   const pq=back((u-.5)/.6);$('#ph').style.opacity=cl((u-.5)*5);$('#ph').style.transform='translateY('+(1-pq)*160+'px)';
   $('#ph').style.transform+=' scale('+(lerp(1,1.03,cl(u/2.2))*lerp(1,1.2,eio(cl((u-2.0)/.8)))).toFixed(4)+')';   // B1: slow push on the whole app, then the camera pushes in on the mat for Up close / Aerial / swipes (holiday intro v5)
   // phone: Table -> Up close -> Aerial (real live captures), then two real swipes with Oh My Mahjong racks (v9 timing)
   const tm=[2.4,3.8],sw0=[5.2,6.7],SD=1.3;let base=0,over=-1,ov=0,fl=-1,fr=0;
   if(u>=tm[0])base=1;if(u>=tm[1])base=2;
   if(u>=tm[0]&&u<tm[0]+.3){base=0;over=1;ov=(u-tm[0])/.3}
   if(u>=tm[1]&&u<tm[1]+.3){base=1;over=2;ov=(u-tm[1])/.3}
   if(u>=sw0[0]){if(u<sw0[0]+SD){fl=2;base=3;fr=(u-sw0[0])/SD}else base=3}
   if(u>=sw0[1]){if(u<sw0[1]+SD){fl=3;base=4;fr=(u-sw0[1])/SD}else base=4}
   const sc=$$('#cta .scr');sc.forEach((s,j)=>{s.style.display=(j==base||j==over)?'block':'none';s.style.opacity=j==over?ov:1;s.style.zIndex=j==over?2:1});
   const fly=$('#fly');if(fl<0){fly.style.display='none'}else{const sw=eio(cl((fr-.35)/.55));$('#flyi').style.backgroundImage=sc[fl].style.backgroundImage||getComputedStyle(sc[fl]).backgroundImage;fly.style.display=sw>=1?'none':'block';fly.style.transform='translateX('+sw*620+'px) rotate('+sw*20+'deg)';$('#fst').style.opacity=cl((fr-.2)*7);$('#fst').style.transform='scale('+lerp(.4,1,back((fr-.2)/.25))+')'}
  }
 }}''' % (json.dumps(T), json.dumps([d['mat'] for d in OMM]), json.dumps([d['retired'] for d in OMM]),
          json.dumps(['#%02x%02x%02x' % tuple(int(int(d['col'][i:i + 2], 16) * .30 + v * .70) for i, v in ((1, 250), (3, 244), (5, 238))) for d in OMM]), NC, CD, json.dumps(VARIANT), len(screens), PUSH, COVH, PD, FL, PRE)
PAGE = f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{"".join(S)}<script>{JS}</script></body></html>'
open(W + 'reel.html', 'w').write(PAGE)
stills = [float(x) for x in arg('--stills').split(',')] if arg('--stills') else None
import io, subprocess as SP, numpy as np

class Enc:   # (7) one encode: raw RGB frames -> libx264 High, CRF 17, preset veryfast, 30fps, bt709, faststart
    def __init__(self, out):
        self.p = SP.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'veryfast',
                           '-crf', '17', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', out], stdin=SP.PIPE)
        self.n = 0
    def add(self, im): self.p.stdin.write(im.convert('RGB').tobytes()); self.n += 1
    def close(self): self.p.stdin.close(); assert self.p.wait() == 0

# ---------- (5) the end card: approved motion, new branding ----------
END = B + 'reel/v2/endcard.mp4'; assert os.path.exists(END), 'approved end card missing'
WORD = R + 'assets/brand/mahjmatchmaker-wordmark-notag.png'   # the real wordmark with the flame j (R5 lockups: same wordmark, never redrawn)
TAG = 'Matching tiles, mats and racks across brands'
EH = f'''<html><head><meta charset=utf-8><style>{CSS}
body{{background:transparent!important}} .e{{position:absolute;left:0;right:0;text-align:center}} .w{{display:inline-block;padding:24px}} #e4{{padding:70px;margin:-46px}}   /* v10.2: room for the whole button shadow (24px clipped it: a hard edge at y ~1027) */</style></head><body>
<div class="e" style="top:306px"><div class="w" id="e0"><img src="{fu(WORD)}" style="width:600px;display:block"></div></div>
<div class="e" style="top:381px"><div class="w" id="e1"><div style="width:582px;height:10px;border-radius:10px;background:linear-gradient(90deg,#f56c8c 0 8.333%,#e5534b 8.333% 16.667%,#f28a6a 16.667% 25%,#f5a03d 25% 33.333%,#f4cd4b 33.333% 41.667%,#b9cf5c 41.667% 50%,#57b06f 50% 58.333%,#2fb0a2 58.333% 66.667%,#5fb4e6 66.667% 75%,#2f6fc4 75% 83.333%,#7f6bcb 83.333% 91.667%,#c67cc4 91.667% 100%)"></div>
 <div style="width:582px;margin-top:10px;font:700 15.5px/1.2 Bit;letter-spacing:.16em;text-transform:uppercase;color:{NAV2};white-space:nowrap;text-align:center">{TAG}</div></div></div>
<div class="e" style="top:476px"><div class="w" id="e2"><span style="font:104px/1.1 Cap;color:{NAV2};white-space:nowrap;word-spacing:-.07em;position:relative">Find <span style="font:italic 600 108px/1 PF;color:{YOUR};padding:0 .04em">Your</span> Mat-ch<sup style="font:600 26px Bit;position:absolute;top:6px;margin-left:4px">&trade;</sup></span></div></div>
<div class="e" style="top:624px"><div class="w" id="e3"><div style="font:italic 600 52px/1.28 PF;color:{NAV2}">Match Year of the Goat with 2,000+ mats<br>&amp; racks across brands</div></div></div>
<div class="e" style="top:840px"><div class="w" id="e4"><span style="{PAIR};zoom:2.6">Shop now &middot; use code MAHJMATCH</span></div></div>
</body></html>'''
def end_layers(pg):
    open(W + 'end.html', 'w').write(EH); pg.goto('file://' + W + 'end.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    out = []
    for i in range(5):
        pg.evaluate('i=>document.querySelectorAll(".w").forEach((e,j)=>e.style.visibility=j==i?"visible":"hidden")', i); el = pg.query_selector(f'#e{i}'); bb = el.bounding_box()
        im = Image.open(io.BytesIO(el.screenshot(omit_background=True))).convert('RGBA'); out.append((im, bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2))
        assert bb['x'] >= 0 and bb['x'] + bb['width'] <= 1080, ('end card element too wide', i, bb)
    return out
def frames(mp4):
    p = SP.Popen(['ffmpeg', '-v', 'error', '-i', mp4, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=SP.PIPE)
    while True:
        b = p.stdout.read(1080 * 1920 * 3)
        if len(b) < 1080 * 1920 * 3: break
        yield np.frombuffer(b, np.uint8).reshape(1920, 1080, 3)
def end_card(layers, enc=None, pick=None):
    last = None
    for last in frames(END): pass
    last = last.astype(int); obg = last[5, 5].copy()
    BANDS = [(220, 420), (420, 520), (520, 660), (660, 850), (850, 975)]   # flame, wordmark, title, line, shop pill (measured on the approved card)
    ref = [(np.abs(last[a:b] - obg).sum(2) > 30) for a, b in BANDS]; refy = [np.nonzero(m)[0].mean() for m in ref]
    gnd = np.array([int(GROUND[i:i + 2], 16) for i in (1, 3, 5)]); delta = gnd - obg; CUT = 1068   # the logo wall (y >= 1068) is the approved footage, ground shifted to the new off-white
    GATE = [0, 0, 14, 22, 30]   # first frame each band's own element moves (earlier counts are the neighbour sliding through)
    shots = {}
    for fi, f in enumerate(frames(END)):
        f = f.astype(int); ks = []; dys = []
        for j, ((a, b), m) in enumerate(zip(BANDS, ref)):
            mm = np.abs(f[a:b] - obg).sum(2) > 30; k = mm.sum() / m.sum() if fi >= GATE[j] else 0.0
            ks.append(k); dys.append(np.nonzero(mm)[0].mean() - refy[j] if mm.sum() > 50 and fi >= GATE[j] else 0.0)
        wh = ((f[1072:1140] >= 252).all(2)).sum(1); top = next((1072 + i for i, n in enumerate(wh) if n > 300), None)   # the first logo row's top edge (white chips) in THIS frame
        cut = max(CUT, top) if top is not None and top < 1140 else CUT   # v10.2: nothing of the old pill (border + shadow to y 1079) survives above the chips
        out = np.empty((1920, 1080, 3), np.uint8); out[:cut] = gnd; out[cut:] = np.clip(f[cut:] + delta, 0, 255)
        im = Image.fromarray(out).convert('RGBA')
        # motion per element = the old element's measured motion: pops (scale = sqrt of coverage, incl. its overshoot) for logo, title, pill; fade + rise for the bar/tagline and the line
        for j, (L, cx, cy) in enumerate(layers):
            k = ks[j]
            if k <= 0.005: continue
            if j in (0, 2, 4): s, al, dy = max(.05, k ** .5), 1.0, 0.0
            else: s, al, dy = 1.0, min(1.0, k), dys[j] * (.35 if j == 1 else 1)   # the bar rises 1/3 as far as the old wordmark did, so it never passes through the logo
            L2 = L if abs(s - 1) < .002 else L.resize((max(1, round(L.width * s)), max(1, round(L.height * s))), Image.LANCZOS)
            if al < 1: L2 = L2.copy(); L2.putalpha(L2.getchannel('A').point(lambda v: round(v * al)))
            im.alpha_composite(L2, (round(cx - L2.width / 2), round(cy + dy - L2.height / 2)))
        im = im.convert('RGB')
        if enc: enc.add(im)
        if pick and fi in pick: shots[fi] = im
    return shots

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + W + 'reel.html'); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
    for uu in [split, faces, side, mat, chest, rcover] + cards + mats + list(cardp.values()) + SCR: pg.evaluate('u=>{const i=new Image();i.src=u;return i.decode().catch(()=>0)}', uu)
    pg.wait_for_timeout(400)
    if stills is not None:
        sd = W + 'stills/'; os.makedirs(sd, exist_ok=True)
        for s in stills: pg.evaluate('t=>render(t)', s); pg.screenshot(path=f'{sd}{s:06.2f}.jpg', type='jpeg', quality=88)
        if arg('--end'):
            pe = b.new_page(viewport={'width': 1080, 'height': 1920}); lay = end_layers(pe)
            for fi, im in end_card(lay, pick={int(x) for x in arg('--end').split(',')}).items(): im.save(f'{sd}end{fi:03d}.jpg', quality=88)
        b.close(); print(sd, json.dumps(T)); sys.exit()
    final = OUT + f'{KEY}-reel.mp4'; enc = Enc(final)
    for f in range(round(BODY * FPS)):
        pg.evaluate('t=>render(t)', f / FPS); enc.add(Image.open(io.BytesIO(pg.screenshot(type='png'))))
    LB = []
    for k, (t0, t1) in T.items(): pg.evaluate('t=>render(t)', t1 - .3); LB += [dict(x, scene=k) for x in textfit.audit(pg, False) if 'screen' not in x['text'].lower()]
    json.dump(LB, open(final + '.lines.json', 'w'), indent=0)
    pg.evaluate("t=>{render(t);const m=document.createElement('div');m.style.cssText='position:absolute;left:290px;top:1626px;width:500px;height:108px;border-radius:26px;background:#fff;box-shadow:0 6px 18px rgba(30,20,60,.25);font:700 40px/108px Bit;color:#0a66c2;text-align:center;z-index:99999';m.textContent='\\u{1F517} YEAR OF THE GOAT';document.body.appendChild(m)}", T['chest'][0] + 2.5)
    pg.screenshot(path=OUT + 'story-link-preview.png')
    pe = b.new_page(viewport={'width': 1080, 'height': 1920}); lay = end_layers(pe); b.close()
    end_card(lay, enc); enc.close()
dur = float(SP.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final], capture_output=True, text=True).stdout)
mbps = round(os.path.getsize(final) * 8 / dur / 1e6, 2)
import shutil; shutil.copy(B + 'reel/v10/cover.jpg', OUT + 'cover.jpg')   # = v9/v10/v10.1 cover   # v10's cover = v9's, unchanged (the list does not touch it)
json.dump({'scenes': T, 'body_s': BODY, 'total_s': dur, 'mbps': mbps, 'encode': 'raw RGB -> libx264 High CRF 17 veryfast 30fps, one pass', 'match_cards': 'album-flip template (cover + 8 pages)',
           'album_flip_cards': str(BOOK), 'chest_push': f'scale 1 -> {PUSH} across the hold (v5.2 motion)', 'end_card': 'reel/v2/endcard.mp4 motion re-applied to the new-brand elements (single encode)'}, open(OUT + 'timeline.json', 'w'), indent=1)
print(final, dur, 's', mbps, 'Mbps')
