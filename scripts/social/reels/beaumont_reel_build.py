#!/usr/bin/env python3
"""Beaumont FYM reel (Dec 6 2026), same format as the Deco Indigo reel v2 she approved:
cover 1s -> 'Match Beaumont up in Find Your Mat-ch' 2s -> 9 table flashes 1s each -> views (table, up close x2, aerial)
-> rack swaps -> stickers & match cards -> shop -> 'your turn' card 3s -> animated end card 7s. 1080x1920, 30fps, silent (she adds the song).
Frames are built ON the Deco v2 frames (same phone, same positions): only the app screen and the words change.
Raws: scripts/social/reels/beaumont_raws.py. Usage: python3 scripts/social/reels/beaumont_reel_build.py"""
import os, subprocess, tempfile, asyncio, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
DECO = R + 'assets/social/deco-indigo-launch/reel/v2/'; RAW = R + 'assets/social/beaumont-launch/fym-phones/raw/'
OUT = R + 'assets/social/beaumont-launch/reel/v1/'; os.makedirs(OUT, exist_ok=True)
NAVY = (5, 70, 137); BG = (250, 240, 235)
cap = lambda s: ImageFont.truetype(R + 'assets/fonts/CaprasimoMM.ttf', s)
SX, W = 85, 910                      # app screen inside the Deco phone frames (measured Dec 6: hook y=390, headline frames y=546)
def screen(tpl, raw, sy, cut=None):
    im = Image.open(DECO + tpl).convert('RGB'); r = Image.open(RAW + raw).convert('RGB')
    if cut:   # shop screens: keep the app's top bar, drop the unrelated suggestion row above 'Shop your match'
        r2 = Image.new('RGB', r.size, (255, 255, 255)); r2.paste(r.crop((0, 0, r.width, cut[0])), (0, 0)); r2.paste(r.crop((0, cut[1], r.width, r.height)), (0, cut[0])); r = r2
    r = r.resize((W, int(r.height * W / r.width)), Image.LANCZOS); im.paste(r.crop((0, 0, W, 1920 - sy)), (SX, sy)); return im
def ctr(d, t, f, y, c=NAVY):
    w = d.textlength(t, font=f); d.text(((1080 - w) / 2, y), t, font=f, fill=c)
def head(im, l1, l2):
    d = ImageDraw.Draw(im); d.rectangle((0, 170, 1080, 348), fill=im.getpixel((20, 300))); ctr(d, l1, cap(74), 186); ctr(d, l2, cap(74), 266); return im
F = {}
# cover
F['00-cover'] = Image.open(R + 'assets/covers/albums/reel-tall/beaumont.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS)
# 'Match Beaumont up in / Find Your Mat-ch / Comment MATCH for the link' (lines 2-3 are the Deco frame's own pixels)
im = screen('cta.png', 'lily.png', 546); d = ImageDraw.Draw(im); d.rectangle((0, 180, 1080, 274), fill=im.getpixel((20, 300)))
s = 60
while ImageDraw.Draw(im).textlength('Match Deco Indigo up in', font=cap(s + 1)) <= 901: s += 1
bb = cap(s).getbbox('Match'); ctr(d, 'Match Beaumont up in', cap(s), 200 - bb[1]); F['01-cta'] = im
# Dec 6 7:02pm (Tiffany: 'Your is constantly not aligned'): the Deco frame's own 'Find Your Mat-ch' line had 'Your' 15px below the
# baseline. Redraw the line with one shared baseline (scripts/social/fym_headline.py) and refuse the frame if it is still off.
sys.path.insert(0, R + 'scripts/social'); import fym_headline as FH
d.rectangle((0, 262, 1080, 352), fill=im.getpixel((20, 300))); FH.draw_fym(d, 540, 334, s, NAVY)
ok_, bots_ = FH.check_baseline(im, (100, 262, 980, 352), NAVY); assert ok_, ('Find Your Mat-ch baseline off', bots_)
F['01-cta'] = im
HOOK = ['omm-' + n for n, _ in __import__('json').load(open(R + 'assets/social/beaumont-launch/fym-table/omm-order.json'))]   # her 24 OMM matches in her order (Dec 6 7:20pm)
for i, m in enumerate(HOOK): F[f'{i + 2:02d}-hook-{m}'] = screen('hook-hawthorne.png', m + '.png', 390)
n = len(HOOK) + 2
for raw, l1, l2 in [('lily', 'Choose your view', 'Table'), ('view-close', 'Choose your view', 'Up close'), ('view-aerial', 'Choose your view', 'Aerial'),
                    ('rack-tort', 'Swap racks:', 'Tortoise'), ('rack-white', 'Swap racks:', 'White'), ('rack-clear', 'Swap racks:', 'Clear')]:
    F[f'{n:02d}-{raw}'] = head(screen('view-table.png', raw + '.png', 546), l1, l2); n += 1
# stickers + match cards: headline pixels from the Deco frame, our cards tilted on the cream page
hd = Image.open(DECO + 'card-1.png').convert('RGB').crop((0, 170, 1080, 370))
def cardframe(raw, wid, ang, cy):
    im = Image.new('RGB', (1080, 1920), BG); im.paste(hd, (0, 170))
    c = Image.open(RAW + raw).convert('RGBA'); c = c.resize((wid, int(c.height * wid / c.width)), Image.LANCZOS)
    if c.getextrema()[3][0] == 255:   # opaque card: round the corners a little
        m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 14, fill=255); c.putalpha(m)
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', (c.width + 120, c.height + 120), (0, 0, 0, 0)); sh.paste((120, 80, 80, 110), (60, 78), c.getchannel('A')); sh = sh.filter(ImageFilter.GaussianBlur(22))
    x, y = 540 - c.width // 2, cy - c.height // 2
    im.paste(sh, (x - 60, y - 60), sh); im.paste(c, (x, y), c); return im
F[f'{n:02d}-card-0'] = cardframe('card-0.png', 640, 5, 1110); n += 1
for raw, ang in [('card-1', -2), ('card-2', 2), ('card-3', -2)]: F[f'{n:02d}-{raw}'] = cardframe(raw + '.png', 730, ang, 1090); n += 1
for i in range(4): F[f'{n:02d}-shop-{i}'] = head(screen('shop-0.png', f'shop-{i}.png', 546, (126, 692)), 'Shop your', 'selections'); n += 1
for k, im in F.items(): im.save(OUT + k + '.png')
subprocess.check_call([sys.executable, R + 'scripts/social/reels/yourturn_card.py', OUT + f'{n:02d}-yourturn.png'] + [RAW + m + '.png' for m in HOOK])
# end card: the Deco animated end card with its one set-specific line replaced
from playwright.async_api import async_playwright
T = tempfile.mkdtemp()
async def line():
    h = f"""<html><head><meta charset=utf8><style>@font-face{{font-family:PF;font-style:italic;font-weight:700;src:url('file://{R}assets/fonts/playfair-display-latin-700-italic.woff2')}}
    *{{margin:0}}body{{background:#fbf6ef;width:1080px;height:190px}}div{{font:italic 700 60px/70px PF;color:#054689;text-align:center;padding-top:26px}}</style></head>
    <body><div>Match Beaumont with 1,500+ mats<br>&amp; racks across brands</div></body></html>"""
    open(T + '/l.html', 'w').write(h)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox']); pg = await b.new_page(viewport={'width': 1080, 'height': 190})
        await pg.goto('file://' + T + '/l.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300); await pg.screenshot(path=T + '/line.png'); await b.close()
asyncio.run(line())
os.makedirs(T + '/e'); subprocess.check_call(['ffmpeg', '-v', 'error', '-i', DECO + 'endcard.mp4', T + '/e/%04d.png'])
Y0, Y1 = 660, 850; new = np.asarray(Image.open(T + '/line.png').convert('RGB')).astype(float)
fr = sorted(os.listdir(T + '/e')); last = np.asarray(Image.open(T + '/e/' + fr[-1]).convert('RGB')).astype(float)[Y0:Y1]
bg = np.array([251, 246, 239.]); full = (np.abs(last - bg).sum(2) > 30).sum()
for f in fr:
    a = np.asarray(Image.open(T + '/e/' + f).convert('RGB')).astype(float); reg = a[Y0:Y1]
    k = min(1.0, (np.abs(reg - bg).sum(2) > 30).sum() / full)
    a[Y0:Y1] = bg * (1 - k) + new * k if k > 0.02 else bg
    Image.fromarray(a.round().astype('uint8')).save(T + '/e/' + f)
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', T + '/e/%04d.png', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', OUT + 'endcard.mp4'])
Image.open(T + '/e/' + fr[-1]).save(OUT + 'end.png')
# assemble
segs = []
for k in sorted(x[:-4] for x in os.listdir(OUT) if x[:2].isdigit() and x.endswith('.png')):
    d_ = 2.0 if 'cta' in k or 'view-close' in k else 3.0 if 'yourturn' in k else 0.6 if '-hook-' in k else 1.0   # 24 hook mats at 0.6s
    o = f'{T}/{k}.mp4'; subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(d_), '-i', OUT + k + '.png', '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', o]); segs.append(o)
segs.append(OUT + 'endcard.mp4'); open(T + '/l.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', T + '/l.txt', '-c', 'copy', OUT + 'beaumont-fym-reel.mp4'])
print(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT + 'beaumont-fym-reel.mp4']).decode())
