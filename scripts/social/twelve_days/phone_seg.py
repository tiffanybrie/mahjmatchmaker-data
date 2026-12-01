"""12 Tile Sets of Christmas: 'Or be the matchmaker' Find Your Mat-ch phone segment (Tiffany Dec 1 1:01pm).
White iPhone rising from the bottom, the brand's own mats in Table view, swiped right one by one with a heart pop.
Usage: phone_seg.py <raw dir> <pill text, e.g. "Anders Ruff mats · Table view"> <out.mp4> name1 name2 ...  (raw/<name>.png = 390x844@3 captures from fym_raws.py)"""
import sys, os, subprocess, math, shutil
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
R = '/home/claude/mahjmatchmaker-data'; F = R + '/scripts/social/tileprofile/fonts'
raw, brand, out, names = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3]), sys.argv[4:]
W, H, FPS = 1080, 1920, 24; wd = out + '_work'; shutil.rmtree(wd, ignore_errors=True); os.makedirs(wd + '/f')
# background with headline (html for fonts)
html = f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;font-weight:600;src:url({F}/playfair-display-latin-600-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
body{{margin:0}}.c{{width:1080px;height:1920px;background:repeating-linear-gradient(45deg,#c8102e 0 22px,#fff 22px 44px);padding:26px;box-sizing:border-box}}
.in{{width:100%;height:100%;background:#f7ede3;border-radius:20px;text-align:center;padding-top:200px;box-sizing:border-box}}
h1{{font:92px/1 Cap;color:#b3122b;margin:0}}h2{{font:78px/1.05 Cap;color:#1d6b3f;margin:6px 0 0}}h2 i{{font:italic 600 82px PF}}
.p{{display:inline-block;margin-top:22px;background:#1d6b3f;color:#fff;font:700 34px Bit;padding:12px 30px;border-radius:40px}}</style></head>
<body><div class="c"><div class="in"><h1>Or be the matchmaker</h1><h2>in Find <i>Your</i> Mat-ch</h2><div class="p">{brand}</div></div></div></body></html>'''
open(wd + '/bg.html', 'w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H}); pg.goto('file://' + wd + '/bg.html'); pg.wait_for_timeout(700)
    pg.screenshot(path=wd + '/bg.png'); b.close()
bg = Image.open(wd + '/bg.png').convert('RGB')
SW = 760; scr = [Image.open(f'{raw}/{n}.png').convert('RGB').resize((SW, int(SW * 2532 / 1170))) for n in names]
SH = scr[0].height; PX = (W - SW) // 2; PY0 = 680
frame = Image.new('RGBA', (SW + 40, SH + 40), (0, 0, 0, 0)); ImageDraw.Draw(frame).rounded_rectangle((0, 0, SW + 39, SH + 39), 70, fill=(250, 250, 250, 255), outline=(205, 205, 210, 255), width=4)
mask = Image.new('L', (SW, SH), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, SW - 1, SH - 1), 54, fill=255)
heart = Image.open(R + '/assets/brand/flame-heart-holiday.png').convert('RGBA')
HOLD, SWIPE = 1.15, 0.35; per = HOLD + SWIPE; rise = 0.6; total = rise + per * len(names)
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
for i in range(int(total * FPS)):
    t = i / FPS; im = bg.copy()
    py = PY0 + int((1 - ease(t / rise)) * 700)
    k = min(len(names) - 1, int(max(0, t - rise) // per)); lt = max(0, t - rise) - k * per
    phone = Image.new('RGB', (SW, SH), (255, 255, 255)); phone.paste(scr[k], (0, 0))
    if lt > HOLD and k + 1 < len(names):  # swipe right: current card slides right + tilts, next one under it
        x = ease((lt - HOLD) / SWIPE); nxt = scr[k + 1].copy(); cur = scr[k].copy()
        phone = nxt.copy(); dx = int(x * SW * 1.1); phone.paste(cur, (dx, 0))
    im.paste(frame, (PX - 20, py - 20), frame); im.paste(phone, (PX, py), mask)
    if lt > HOLD - 0.25 and k + 1 <= len(names):  # heart pop on the like
        hx = ease((lt - HOLD + 0.25) / 0.3); s = int(60 + 120 * hx); hh = heart.resize((s, int(s * heart.height / heart.width)))
        a = hh.split()[3].point(lambda v: int(v * (1 - max(0, (lt - HOLD) / SWIPE)) if lt > HOLD else v)); hh.putalpha(a)
        im.paste(hh, (PX + SW - s // 2 - 60, py + 420 - s // 2), hh)
    im.save(f'{wd}/f/{i:05d}.jpg', quality=90)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{wd}/f/%05d.jpg', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
shutil.rmtree(wd); print(out, round(total, 1), 's')
