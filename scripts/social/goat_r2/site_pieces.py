#!/usr/bin/env python3
"""Year of the Goat, launch-day SITE + PROFILE pieces (Tiffany Dec 10 3:45pm: the pieces that "always get forgotten"). Nothing here touches
the live site or the Instagram profile: it builds the assets and staged blocks, and the previews shown on the review page.
  (b) /links "latest album" card: assets/links/v2/feature-year-of-the-goat.jpg (896x492) + album-year-of-the-goat.jpg (280x350)
      + the staged card HTML and a preview (site/livepatch/links-goat-dec10/)
  (c) homepage hero, Goat version, SAME layout and words as the live hero (site/livepatch/home-hero-goat-dec10/live-hero-dec10-rollback.html, read from the public page Dec 10): the phone plays the real
      Find Your Mat-ch (1.25.18) swiping the Goat tiles through Oh My Mahjong mats, the two cards are real app match cards
      -> assets/albums/fym-band/year-of-the-goat/{card-a.jpg,card-b.jpg,screen.mp4,screen-poster.jpg} + site/livepatch/home-hero-goat-dec10/
  ROUND 3 (Tiffany Dec 10 10:59pm): the Instagram BIO NEVER CHANGES (no bio step in this kit). Her "link in bio" = the /links page, which gets the latest-album card (b).
  The hero leads with the YEAR OF THE GOAT MAT (poster + a longer first hold), then swipes through her top album mats with CONTRASTING racks
  (screens from fym_capture_r3.py); the second fanned card is the app's Anastasia + Cornflower Blue card (the Chantilly + blue card is gone).
  /links card (Main, Dec 10 night): no plum band; lilac band (the set colour) with a peach 'New' pill lettered in green.
Usage: python3 scripts/social/goat_r2/site_pieces.py"""
import os, sys, json, subprocess, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
A = R + 'assets/social/year-of-the-goat-launch/r2/'; FB = R + 'assets/albums/fym-band/year-of-the-goat/'; os.makedirs(FB, exist_ok=True)
LK = R + 'site/livepatch/links-goat-dec10/'; HH = R + 'site/livepatch/home-hero-goat-dec10/'; os.makedirs(LK, exist_ok=True); os.makedirs(HH, exist_ok=True)
F = R + 'scripts/social/tileprofile/fonts'
def cover(im, w, h, cx=.5, cy=.5):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((im.width - w) * cx); y = round((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
# ---- (b) /links ----
cover(Image.open(A + 'p/tiles-persp.jpg').convert('RGB'), 896, 492, .62, .45).save(R + 'assets/links/v2/feature-year-of-the-goat.jpg', quality=90)
cover(Image.open(R + 'assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg').convert('RGB'), 280, 350).save(R + 'assets/links/v2/album-year-of-the-goat.jpg', quality=88)
CARD = '''<a class="nw" href="https://www.mahjmatchmaker.com/year-of-the-goat-mahjong-tile-matches" style="background:#887295;box-shadow:0 10px 24px rgba(136,114,149,.34)"><img src="{IMG}" alt="Year of the Goat mahjong tiles" width="448" height="246"><div><span class="new" style="color:#48652f;background:#f8cfba">New</span><b>Year of the Goat<small>Oh My Mahjong · Our latest album · code MAHJMATCH</small></b><span style="font-size:26px">›</span></div></a>'''
open(LK + 'card.html', 'w').write(CARD.replace('{IMG}', 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@<COMMIT>/assets/links/v2/feature-year-of-the-goat.jpg') + '\n')
PREV = f'''<html><head><meta charset=utf8><style>@font-face{{font-family:Caprasimo;src:url({F}/Caprasimo.ttf)}}
body{{margin:0;background:#fdf0e6;width:480px;padding:18px 16px;font-family:Montserrat,system-ui,sans-serif;box-sizing:border-box}}
.nw{{display:block;border-radius:22px;overflow:hidden;color:#fff;text-decoration:none}}.nw img{{width:100%;height:auto;display:block}}
.nw div{{padding:12px 16px 14px;display:flex;align-items:center;gap:10px}}.nw .new{{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;background:#fff;border-radius:999px;padding:4px 10px;flex:none}}
.nw b{{font-family:Caprasimo,Georgia,serif;font-weight:400;font-size:26px;flex:1;line-height:1.05}}.nw small{{display:block;font-family:Montserrat,system-ui,sans-serif;font-size:13px;opacity:.95;margin-top:4px}}</style></head><body>{CARD.replace('{IMG}', 'file://' + R + 'assets/links/v2/feature-year-of-the-goat.jpg')}</body></html>'''
open(LK + 'preview.html', 'w').write(PREV)
# ---- (c) homepage hero ----
Image.open(A + 'fym/card-goat.jpg').resize((480, 853), Image.LANCZOS).save(FB + 'card-a.jpg', quality=86)
Image.open(A + 'fym3/card-anastasia.jpg').resize((480, 853), Image.LANCZOS).save(FB + 'card-b.jpg', quality=86)
scr = ['file://' + A + x['img'] for x in json.load(open(A + 'fym3/meta.json'))['screens']]; HOLD = 1.3; K = 468 / 1170.0; n = len(scr)
PG = f'''<html><head><style>*{{margin:0}}body{{width:468px;height:1012px;overflow:hidden;background:#fff;position:relative}}.s{{position:absolute;inset:0;background-size:100% auto;background-repeat:no-repeat}}</style></head><body>
{''.join(f'<div class="s" style="background-image:url({s})"></div>' for s in scr)}
<div id="fly" style="position:absolute;left:{36*K}px;top:{150*K}px;width:{1098*K}px;height:{1266*K}px;border-radius:{60*K}px;overflow:hidden;box-shadow:0 10px 24px rgba(30,20,60,.3);transform-origin:50% 120%"><div id="fi" style="position:absolute;left:{-36*K}px;top:{-150*K}px;width:468px;height:1012px;background-size:100% auto;background-repeat:no-repeat"></div>
<div id="st" style="position:absolute;right:22px;top:22px;width:120px;height:120px;border-radius:50%;background:#f56c8c;display:flex;align-items:center;justify-content:center"><svg width="72" height="72" viewBox="0 0 24 24"><path d="M12 21.5C5.5 16.6 2 13.2 2 8.9 2 5.9 4.4 3.5 7.3 3.5c1.9 0 3.6 1 4.7 2.5 1.1-1.5 2.8-2.5 4.7-2.5 2.9 0 5.3 2.4 5.3 5.4 0 4.3-3.5 7.7-10 12.6z" fill="#fff"/></svg></div></div>
<script>const S=[...document.querySelectorAll('.s')],N={n},SD=1.4,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eio=x=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}},back=x=>{{x=cl(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
function render(t){{t=Math.max(0,t-{HOLD});const i=Math.floor(t/SD)%N,fr=(t/SD)%1,nx=(i+1)%N,sw=eio(cl((fr-.55)/.4));S.forEach((s,j)=>s.style.display=j==(sw>0?nx:i)?'block':'none');
 const f=document.getElementById('fly');document.getElementById('fi').style.backgroundImage=S[i].style.backgroundImage;f.style.display=sw>=1?'none':'block';f.style.transform='translateX('+sw*660+'px) rotate('+sw*20+'deg)';
 const st=document.getElementById('st');st.style.opacity=cl((fr-.38)*8);st.style.transform='scale('+(.4+.6*back((fr-.38)/.2))+')'}}render(0)</script></body></html>'''
T = '/home/claude/goat4/tmp/html/'; os.makedirs(T, exist_ok=True); open(T + 'hero-screen.html', 'w').write(PG)
HERO = open(HH + 'live-hero-dec10-rollback.html').read()   # the hero block as it is LIVE on Dec 10 (read from the public page; also the rollback copy)
assert HERO.count('/assets/albums/fym-band/beaumont/') == 5
# Tiffany Dec 10 11:48pm: Mahj Matchmaker is the speaker: "or browse OUR Match Albums". The rollback file stays the true copy of what is live
# (it still says "my"); the staged block carries the new wording so the next live paste has it.
assert HERO.count('or browse my Match Albums') == 1; STAGED = HERO.replace('or browse my Match Albums', 'or browse our Match Albums')
base = HERO.split('/assets/albums/fym-band/beaumont/')[0].rsplit('"', 1)[1]
shutil.copy(R + 'assets/albums/fym-band/beaumont/frame.webp', FB + 'frame.webp')
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 468, 'height': 1012}); pg.goto('file://' + T + 'hero-screen.html'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(500)
    for s in scr: pg.evaluate('u=>{const i=new Image();i.src=u;return i.decode()}', s)
    pg.screenshot(path=FB + 'screen-poster.jpg', type='jpeg', quality=88)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '24', '-c:v', 'mjpeg', '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-movflags', '+faststart', '-an', FB + 'screen.mp4'], stdin=subprocess.PIPE)
    for f in range(round((HOLD + 1.4 * n) * 24)): pg.evaluate('t=>render(t)', f / 24); ff.stdin.write(pg.screenshot(type='jpeg', quality=93))
    ff.stdin.close(); assert ff.wait() == 0; pg.close()
    # the staged block: the live hero with ONLY its five asset URLs swapped to the Goat set (pin <COMMIT> + warm jsDelivr at paste time)
    goat = STAGED.replace(base + '/assets/albums/fym-band/beaumont/', 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@<COMMIT>/assets/albums/fym-band/year-of-the-goat/')
    open(HH + 'hero-goat.html', 'w').write(goat)
    local = STAGED.replace(base + '/assets/albums/fym-band/beaumont/', 'file://' + FB)
    for w, h, nme, sc in ((1280, 760, 'desktop', 1), (390, 1010, 'phone', 2)):
        pv = f'''<html><head><meta charset=utf8><meta name=viewport content="width=device-width"><style>@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}@font-face{{font-family:Bit;src:url({F}/bitter-latin-700-normal.woff2);font-weight:700}}@font-face{{font-family:Bit;src:url({F}/bitter-latin-400-normal.woff2)}}
body{{margin:0;font-family:Bit,Georgia,serif;color:#1f3a6b;background:radial-gradient(circle at 78% 62%,#fbe1e8 0,#fbe1e8 38%,transparent 38.2%),radial-gradient(circle at 0% 110%,#fbe1e8 0,#fbe1e8 16%,transparent 16.2%),#fbf3ea}}
.top{{background:#fff;padding:{'22px 40px' if w > 800 else '16px 18px'};display:flex;align-items:center;gap:26px;font-size:14px;color:#e36a8f}}.top img{{height:{'46px' if w > 800 else '40px'}}}
.mmh h1{{font-family:Cap;font-style:italic;font-weight:400;color:#f56b8b}}</style></head><body><div class="top"><img src="file://{R}assets/brand/mahjmatchmaker-wordmark.png">{'<span style="background:#c8325f;color:#fff;border-radius:99px;padding:6px 14px">Find Your Mat-ch&trade;</span><span>Discount Codes</span><span>Match Albums</span><span>Mat Gallery</span><span>Holiday</span><span>Shop My Finds</span><span>Blog</span>' if w > 800 else ''}</div>{local}</body></html>'''
        open(T + f'hero-{nme}.html', 'w').write(pv)
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=sc); pg.goto('file://' + T + f'hero-{nme}.html'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(700)
        pg.screenshot(path=HH + f'home-hero-goat-{nme}.png'); pg.close()
    pg = b.new_page(viewport={'width': 480, 'height': 400}, device_scale_factor=2); pg.goto('file://' + LK + 'preview.html'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(300)
    pg.locator('body').screenshot(path=LK + 'links-card-goat.png'); b.close()
print('ok', os.path.getsize(FB + 'screen.mp4'))
