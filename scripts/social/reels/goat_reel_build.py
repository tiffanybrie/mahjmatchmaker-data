#!/usr/bin/env python3
"""Year of the Goat launch reel (Dec 10 2026). Tiffany's creative direction (11:52am, via Main): goal = Oh My Mahjong REPOSTS it; angle = 52 Pantone
colours + natural dovetailed wood backs, so the tiles match everything; OMM leads (her OMM matches #1-21 in HER order, Year of the Goat mat first);
hero = the tiles next to the match cards, big rich close-ups (faces, wood, the lavender lacquered chest); always plug Find Your Mat-ch. It does
NOT have to look like the Find Your Mat-ch reels. Standard pieces kept: a real cover (her album cover pick, the backs/faces split), Instagram
safe zones (no text above y=250 or below y=1580), the approved animated end card (scripts/social/reels/set_endcard.py = the Deco/Beaumont
end card, same motion + hold), silent (she adds her song: Glamorous, Fergie ft. Ludacris).
On-screen words: her caption lines verbatim where they fit ("52 Pantone colors, exquisite floral details, and a lavender lacquered chest.",
"Some dates bring flowers. This one brings an entire heirloom.", "Comment MATCH ...") + short labels (set name, "Her Oh My Mahjong matches").
Usage: python3 scripts/social/reels/goat_reel_build.py   -> assets/social/year-of-the-goat-launch/reel/v1/year-of-the-goat-reel.mp4 (+ frames)"""
import os, sys, json, subprocess, tempfile, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; OUT = R + f'assets/social/{KEY}-launch/reel/v1/'; os.makedirs(OUT, exist_ok=True)
FR = OUT + 'frames/'; shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
F = R + 'scripts/social/tileprofile/fonts'; L = R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/'
spec = json.load(open(R + f'scripts/albumcard/specs/{KEY}_dec09.json'))['mats']
man = json.load(open(R + f'assets/cards/{KEY}/manifest.json'))['cards']
assert [c['mat'] for c in man] == [m['name'] for m in spec], 'cards not in her order'
OMM = [c for c in man if not c['holiday']][:21]   # her OMM batch #1-21 (incl. #15 LoveShackFancy Fleur, her placement)
assert OMM[0]['mat'] == 'Year of the Goat'
u = lambda p: 'file://' + (p if p.startswith('/') else R + p)
CSS = f'''@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:#f6e9df;position:relative;font-family:Bit}}
.k{{font:700 30px Bit;letter-spacing:.2em;text-transform:uppercase;color:#c8325f;text-align:center}}
.h{{font:84px/1.02 Cap;color:#054689;text-align:center}}.q{{font:italic 46px/1.25 PF;color:#062a55;text-align:center}}
.safe{{position:absolute;left:70px;right:70px;top:260px;bottom:340px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px}}'''
def html(body): return f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>'
frames = []   # (name, html, seconds)
# 1 cover: her album cover (tall), the real cover
shutil.copy(R + f'assets/covers/albums/reel-tall/{KEY}.jpg', FR + '00-cover.jpg')
# 2 hook: the faces, big (52 colours), her caption words
frames.append(('01-colors', html(f'''<div style="position:absolute;inset:0;background:url({u(f"assets/social/{KEY}-launch/intro/52-shades-faces.jpg")}) 50% 50%/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:720px;background:linear-gradient(#f6e9df 40%,#f6e9dfe6 75%,#f6e9df00)"></div>
<div style="position:absolute;left:70px;right:70px;top:280px" class="h">Year of the Goat</div>
<div style="position:absolute;left:90px;right:90px;top:390px" class="q">52 Pantone colors, exquisite floral details&hellip;</div>'''), 2.4))
# 3 the wood: natural dovetailed wood backs
frames.append(('03-wood', html(f'''<div style="position:absolute;inset:0;background:#fbf8f4 url({u(L + "10-year-of-the-goat-collection-9795751.jpg")}) 60% 62%/auto 175% no-repeat"></div>
<div style="position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(#f6e9df 45%,#f6e9dfe0 75%,#f6e9df00)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(#f6e9df00,#f6e9dfe8 30%,#f6e9df 55%)"></div>
<div style="position:absolute;left:70px;right:70px;top:280px" class="k">Oh My Mahjong</div><div style="position:absolute;left:70px;right:70px;top:330px" class="h" style="font-size:76px"><span style="font-size:78px">Natural wood backs</span></div>
<div style="position:absolute;left:70px;right:70px;bottom:370px" class="q">52 colors on natural wood:<br>she goes with everything.</div>'''), 2.4))
# 4 the chest: her caption line
frames.append(('02-chest', html(f'''<div class="safe"><div class="q" style="font-size:44px">&hellip;and a lavender lacquered chest.</div>
<img src="{u(f"assets/social/{KEY}-launch/intro/baggage-chest-cutout.png")}" style="width:860px;filter:drop-shadow(0 20px 26px rgba(80,40,60,.2))">
<div class="q" style="font-size:40px">Some dates bring flowers.<br>This one brings an entire heirloom.</div></div>'''), 2.8))
# 5 her own mat: the pair
frames.append(('04-own-mat', html(f'''<div class="safe"><div class="k">Her official pair</div><div class="q" style="font-size:50px">&ldquo;It&rsquo;s complicated.<br>I came with my own mat. 💅&rdquo;</div>
<div style="position:relative;width:860px;height:860px"><img src="{u("assets/albums/year-of-the-goat/adds/oh-my-mahjong-year-of-the-goat-mat.jpg")}" style="width:860px;height:860px;object-fit:cover;border-radius:26px;box-shadow:0 18px 40px rgba(6,40,90,.2)">
<img src="{u("assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-circle.jpg")}" style="position:absolute;right:-24px;bottom:-24px;width:330px;height:330px;border-radius:50%;border:10px solid #fff;box-shadow:0 12px 24px rgba(0,0,0,.25)"></div></div>'''), 2.4))
# 6 bridge into the OMM match cards
frames.append(('05-bridge', html(f'''<div class="safe"><div class="q" style="font-size:42px">But we&rsquo;re not letting a little commitment stop us from exploring other mahjong mat and rack combinations.</div>
<img src="{u("assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-circle.jpg")}" style="width:560px;height:560px;border-radius:50%;border:12px solid #fff;box-shadow:0 16px 34px rgba(6,40,90,.2)">
<div class="h" style="font-size:72px">Her Oh My Mahjong matches</div></div>'''), 2.4))
# 7 the hero run: the tiles next to her OMM match cards, in her order (#1-21)
for i, c in enumerate(OMM):
    frames.append((f'{10 + i:02d}-omm-{i + 1}', html(f'''<div style="position:absolute;left:0;right:0;top:270px" class="k">Her Oh My Mahjong matches &middot; {i + 1} of {len(OMM)}</div>
<img src="{u(f"assets/cards/{KEY}/" + c["file"])}" style="position:absolute;left:100px;top:340px;width:880px;height:1100px;border-radius:24px;box-shadow:0 18px 44px rgba(6,40,90,.22)">
<div style="position:absolute;left:0;right:0;top:1470px" class="h" style="font-size:60px"><span style="font-size:58px">{c["mat"]}</span></div>'''), 1.0 if i == 0 else 0.55))
# 8 Find Your Mat-ch plug + the comment keyword (her caption)
frames.append(('40-fym', html(f'''<div class="safe"><div class="h" style="font-size:78px">Match her up<br>yourself in</div>
<div class="h" style="font-size:96px;color:#c8325f">Find <i style="font-family:PF;font-style:italic">Your</i> Mat-ch&trade;</div>
<div class="q" style="font-size:42px">tile, mat and rack combinations</div>
<div style="margin-top:20px;background:#c8325f;color:#fff;font:700 44px Bit;padding:20px 44px;border-radius:60px">Comment MATCH</div>
<div style="font:700 34px Bit;color:#062a55">Code MAHJMATCH at Oh My Mahjong</div></div>'''), 3.0))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h, _ in frames:
        hp = FR + n + '.html'; open(hp, 'w').write(h); pg.goto('file://' + hp); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
        pg.screenshot(path=FR + n + '.png'); os.remove(hp)
    b.close()
# end card: the approved animated one, set line swapped (set_endcard.py)
if not os.path.exists(OUT + 'endcard.mp4'): subprocess.check_call([sys.executable, R + 'scripts/social/reels/set_endcard.py', 'Year of the Goat', OUT])
T = tempfile.mkdtemp(); segs = []
def seg(img, d, zoom=False):
    o = f'{T}/{len(segs):03d}.mp4'
    vf = ("scale=2160:3840,zoompan=z='min(zoom+0.0009,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1080x1920:fps=30,format=yuv420p" % int(d * 30)) if zoom else 'scale=1080:1920,fps=30,format=yuv420p'
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(d), '-i', img, '-vf', vf, '-t', str(d), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', o]); segs.append(o)
seg(FR + '00-cover.jpg', 1.0)
for n, _, d in frames: seg(FR + n + '.png', d, zoom=n in ('01-colors', '02-chest', '03-wood', '04-own-mat'))
segs.append(OUT + 'endcard.mp4')
open(T + '/l.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', T + '/l.txt', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + f'{KEY}-reel.mp4'])
dur = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT + f'{KEY}-reel.mp4']).decode().strip()
shutil.copy(R + f'assets/covers/albums/reel-tall/{KEY}.jpg', OUT + 'cover.jpg')
print(OUT + f'{KEY}-reel.mp4', dur, 's;', len(OMM), 'OMM cards in her order:', [c['mat'] for c in OMM])
