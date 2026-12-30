#!/usr/bin/env python3
"""HOLIDAY version of the set-in-stone reel end card (FYM-REEL-RULES 'END CARD, set in stone', Tiffany Dec 11 8:19pm).

Base = the approved animated end card (assets/social/year-of-the-goat-launch/reel/v2/endcard.mp4: logo motion, logo
rows, timing, hold all unchanged). Only three things are re-drawn, frame by frame, following the original's own
animation (the lockup's pop-in scale and fade are measured from each original frame and applied to the new art):
  1. Find Your Mat-ch lockup: "Your" in holiday red (#b3202a, BRAND-GUIDE), corrected spacing (brand suite #44/#59:
     the "d" of Find sat too far from the "Y" of Your), Find / Mat-ch in the brand navy #1d4584.
  2. the set line: "Match <Set> with 2,000+ mats & racks across brands" (2,000+ = mats + racks, live FYM).
  3. the outline pill: "COMMENT <WORD> FOR THE LINK" (12 Days captions say Comment ALBUM).
  4. (only with --shop TEXT) the pink pill, e.g. "Shop Sunday Mahjong" for a brand with no code (12 Days Day 6: no code anywhere).
Usage: holiday_endcard.py "<Set name>" <outdir> [--word ALBUM] [--num 2,000+] [--shop "Shop Sunday Mahjong"]
Writes <outdir>/endcard.mp4 (lossless-ish CRF 10, decoded again into the reel's single encode) + end.png.
"""
import asyncio, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
EXE = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'  # this container's browser (pip playwright may be a newer build)
BASE = R + 'assets/social/year-of-the-goat-launch/reel/v2/endcard.mp4'
NAVY, RED, LINE_NAVY, GREEN = '#1d4584', '#b3202a', '#054689', '#1a5a3b'
BANDS = {'lockup': (528, 652), 'line': (660, 850), 'cta': (978, 1075)}


def args():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(2)
    o = {'name': a[0], 'out': a[1].rstrip('/') + '/', 'word': 'ALBUM', 'num': '2,000+'}
    for i, x in enumerate(a):
        if x == '--word': o['word'] = a[i + 1]
        if x == '--num': o['num'] = a[i + 1]
        if x == '--shop': o['shop'] = a[i + 1]
    return o


def html(body, w, h):
    return f"""<html><head><meta charset=utf8><style>
@font-face{{font-family:Cap;src:url('file://{R}assets/fonts/Caprasimo.ttf')}}
@font-face{{font-family:PF;font-style:italic;font-weight:700;src:url('file://{R}assets/fonts/playfair-display-latin-700-italic.woff2')}}
@font-face{{font-family:Pop;font-weight:700;src:url('file://{R}assets/fonts/poppins-latin-700-normal.woff2')}}
*{{margin:0;padding:0}}html,body{{background:transparent;width:{w}px;height:{h}px}}
.c{{width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:center}}</style></head>
<body><div class=c>{body}</div></body></html>"""


async def render(o, T):
    fs = 60 if len(o['name']) <= 12 else (52 if len(o['name']) <= 20 else 46)
    parts = {
        'lockup': (html(f"""<div style="white-space:nowrap;line-height:1;color:{NAVY}">
<span style="font:104px Cap">Find</span><span style="font:italic 700 112px PF;color:{RED};margin:0 .17em 0 .2em">Your</span><span style="font:104px Cap">Mat-ch</span><sup style="font:600 30px Pop;vertical-align:58px;margin-left:6px">TM</sup></div>""", 1080, 124), 124),
        'line': (html(f"""<div style="font:italic 700 {fs}px/{fs + 10}px PF;color:{LINE_NAVY};text-align:center">Match {o['name']} with {o['num']} mats<br>&amp; racks across brands</div>""", 1080, 190), 190),
        'cta': (html(f"""<div style="background:#fff;border:3px solid {GREEN};border-radius:99px;width:718px;height:78px;display:flex;align-items:center;justify-content:center;font:700 33px Pop;letter-spacing:.16em;color:{GREEN};box-sizing:border-box;padding-left:.16em">COMMENT {o['word']} FOR THE LINK</div>""", 1080, 97), 97),
    }
    if o.get('shop'):
        parts['shop'] = (html(f"""<div style="background:#c8315d;border-radius:99px;height:108px;padding:0 64px;display:flex;align-items:center;font:700 46px Pop;color:#fff;white-space:nowrap">{o['shop']}</div>""", 1080, 123), 123)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--no-sandbox'], **({'executable_path': EXE} if os.path.exists(EXE) else {}))
        for k, (h, hh) in parts.items():
            open(f'{T}/{k}.html', 'w').write(h)
            pg = await b.new_page(viewport={'width': 1080, 'height': hh})
            await pg.goto(f'file://{T}/{k}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            w = await pg.evaluate('document.querySelector(".c>div").getBoundingClientRect().width')
            assert w <= 1040, f'{k} too wide ({w}px)'
            await pg.screenshot(path=f'{T}/{k}.png', omit_background=True); await pg.close()
        await b.close()


def mask(a, bg):
    return np.abs(a - bg).sum(2) > 30


def main():
    o = args(); os.makedirs(o['out'], exist_ok=True); T = tempfile.mkdtemp()
    asyncio.run(render(o, T))
    os.makedirs(T + '/e'); subprocess.check_call(['ffmpeg', '-v', 'error', '-i', BASE, T + '/e/%04d.png'])
    fr = sorted(os.listdir(T + '/e'))
    last = np.asarray(Image.open(T + '/e/' + fr[-1]).convert('RGB')).astype(float)
    bgrow = np.median(last[:, 5:40], axis=1)  # plain background, per row (keeps any gradient)
    art, ref = {}, {}
    bands = dict(BANDS, **({'shop': (852, 975)} if o.get('shop') else {}))
    for k, (y0, y1) in bands.items():
        im = Image.open(f'{T}/{k}.png').convert('RGBA')
        a = np.asarray(im).astype(float); al = a[..., 3] > 20
        ys, xs = np.nonzero(al); art[k] = (im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)))
        m = mask(last[y0:y1], bgrow[y0:y1, None, :]); yy, xx = np.nonzero(m)
        ref[k] = dict(h=yy.max() - yy.min() + 1, cy=y0 + (yy.max() + yy.min()) / 2, n=m.sum())
    prev = None
    for f in fr:
        im = Image.open(T + '/e/' + f).convert('RGB'); a = np.asarray(im).astype(float)
        for k, (y0, y1) in bands.items():
            band = a[y0:y1]; m = mask(band, bgrow[y0:y1, None, :])
            if m.sum() < 30: continue
            yy, _ = np.nonzero(m)
            if abs((yy.max() + yy.min()) / 2 + y0 - ref[k]['cy']) > 15: continue  # something else passing through (the logo's bounce)
            a[y0:y1] = bgrow[y0:y1, None, :]
            s = (yy.max() - yy.min() + 1) / ref[k]['h']
            if k == 'line': s = 1.0
            op = min(1.0, m.sum() / (ref[k]['n'] * s * s))
            cy = (yy.max() + yy.min()) / 2 + y0
            el = art[k]; w, h = max(1, round(el.width * s)), max(1, round(el.height * s))
            el = el.resize((w, h), Image.LANCZOS); ea = np.asarray(el).astype(float)
            x0, yt = round(540 - w / 2), round(cy - h / 2)
            ya, yb = max(yt, 0), min(yt + h, 1920); xa, xb = max(x0, 0), min(x0 + w, 1080)
            src = ea[ya - yt:yb - yt, xa - x0:xb - x0]; al = (src[..., 3:] / 255.0) * op
            a[ya:yb, xa:xb] = a[ya:yb, xa:xb] * (1 - al) + src[..., :3] * al
        # Dec 30 2026: one frame (the line's first) was mis-measured and flashed 'Match Year of the Goat' + navy boxes at the edges in
        # every holiday reel. Navy at the frame edge = that frame: hold the previous good frame instead.
        edge = a[528:652, 0:30]
        if prev is not None and ((edge[..., 2] - edge[..., 0]) > 60).mean() > .1: a = prev
        prev = a
        Image.fromarray(a.clip(0, 255).round().astype('uint8')).save(T + '/e/' + f)
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', T + '/e/%04d.png', '-vf', 'format=yuv420p',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '10', o['out'] + 'endcard.mp4'])
    Image.open(T + '/e/' + fr[-1]).save(o['out'] + 'end.png')
    __import__('shutil').rmtree(T, ignore_errors=True)   # 210 PNG frames (~175 MB): never leave them behind (Dec 12: filled the disk)
    print(o['out'] + 'endcard.mp4', len(fr), 'frames')


if __name__ == '__main__':
    main()
