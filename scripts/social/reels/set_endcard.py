#!/usr/bin/env python3
"""The approved animated reel END CARD for any set (Dec 10 2026, from beaumont_reel_build.py): the Deco Indigo v2 end card (same logo motion,
speed, rows and hold as her approved reels) with ONLY its one set-specific line replaced. Nothing else on the card changes (rule: reel end
cards reuse the exact approved end card). Writes <out>/endcard.mp4 + <out>/end.png.
Usage: python3 set_endcard.py "<Set name>" <outdir> [mats count text, default 2,000+]"""
import os, sys, subprocess, tempfile, asyncio
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
NAME, OUT = sys.argv[1], sys.argv[2].rstrip('/') + '/'; NUM = sys.argv[3] if len(sys.argv) > 3 else '2,000+'
DECO = R + 'assets/social/deco-indigo-launch/reel/v2/'; os.makedirs(OUT, exist_ok=True); T = tempfile.mkdtemp()
fs = 60 if len(NAME) <= 12 else 52
async def line():
    h = f"""<html><head><meta charset=utf8><style>@font-face{{font-family:PF;font-style:italic;font-weight:700;src:url('file://{R}assets/fonts/playfair-display-latin-700-italic.woff2')}}
    *{{margin:0}}body{{background:#fbf6ef;width:1080px;height:190px}}div{{font:italic 700 {fs}px/{fs + 10}px PF;color:#054689;text-align:center;padding-top:26px}}</style></head>
    <body><div>Match {NAME} with {NUM} mats<br>&amp; racks across brands</div></body></html>"""
    open(T + '/l.html', 'w').write(h)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox']); pg = await b.new_page(viewport={'width': 1080, 'height': 190})
        await pg.goto('file://' + T + '/l.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        assert await pg.evaluate('document.querySelector("div").scrollWidth') <= 1080, 'end-card line too wide'
        await pg.screenshot(path=T + '/line.png'); await b.close()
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
print(OUT + 'endcard.mp4', len(fr), 'frames')
