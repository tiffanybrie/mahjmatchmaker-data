#!/usr/bin/env python3
"""MIDDLE POST: her Top 12 as one designed grid (Year of the Goat, Dec 10 2026). Same look as the approved Deco Indigo album grid
(scripts/social/albumgrid/build.py: cream, Caprasimo title, 'BY <BRAND>', full mats trimmed + centred, tiles framed in navy), but 4x4 with
the tile set filling the centre 2x2, so twelve mats sit around it in HER album order.
Tiffany Dec 10 11:24am: "Top 8 are #1-4 OMM and #1-4 non OMM. Top 12 takes 2 more from each batch (OMM vs Non-OMM) - BE SURE TO USE MY
ORDER FOR SOCIAL MEDIA ASSETS!!" -> Top 12 = OMM #1-6 + non-OMM #22-27, in her order (reading order round the tiles).
Never raw match cards (rule): mats are the brands' own photos, the tiles are the approved split photo.
Usage: python3 top12_grid.py <set> <tiles img> <out.jpg> [--story out-story.jpg]"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'albumgrid'))
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
F = R + 'scripts/social/tileprofile/fonts'
KEY, TILES, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
STORY = sys.argv[sys.argv.index('--story') + 1] if '--story' in sys.argv else None
spec = json.load(open(R + f'scripts/albumcard/specs/{KEY}_dec09.json'))['mats']
man = json.load(open(R + f'assets/cards/{KEY}/manifest.json'))['cards']
assert [c['mat'] for c in man] == [m['name'] for m in spec], 'cards are not in her spec order: rebuild the cards first'
yr = [m for m in spec if not m.get('holiday')]
is_omm = lambda m: m['brand'] == 'Oh My Mahjong' or m['name'] == 'Fleur'   # her #15 LoveShackFancy Fleur sits in her OMM batch (1-21)
omm, non = yr[:21], yr[21:]
assert all(m['brand'] in ('Oh My Mahjong', 'LoveShackFancy') for m in omm) and not any(m['brand'] == 'Oh My Mahjong' for m in non), 'her OMM / non-OMM split moved'
TOP = omm[:6] + non[:6]
CC = json.load(open(R + 'config/colorcards.json'))['sets'][KEY]
W = os.path.join('/tmp', f'top12-{KEY}'); os.makedirs(W, exist_ok=True)
def trim(m, out, size=600):
    im = Image.open(R + m['img']).convert('RGB')
    if m.get('box'): im = im.crop(tuple(m['box']))
    a = np.asarray(im).astype(int); bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
    diff = np.abs(a - bg).sum(2) > 45; rows = np.where(diff.mean(1) > .08)[0]; cols = np.where(diff.mean(0) > .08)[0]
    if len(rows) > 10 and len(cols) > 10 and not m.get('box'): im = im.crop((cols.min(), rows.min(), cols.max() + 1, rows.max() + 1))
    w, h = im.size; s = min(w, h)   # a square crop of the mat itself (most mats are square; keeps the cell full, no white bands)
    im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((size, size), Image.LANCZOS).save(out, quality=92)
for i, m in enumerate(TOP): trim(m, f'{W}/m{i}.jpg')
ti = Image.open(R + TILES).convert('RGB'); s = min(ti.size)
ti.crop(((ti.width - s) // 2, (ti.height - s) // 2, (ti.width - s) // 2 + s, (ti.height - s) // 2 + s)).resize((900, 900), Image.LANCZOS).save(f'{W}/tiles.jpg', quality=92)
cell, gap = 206, 12
pos = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 3), (2, 0), (2, 3), (3, 0), (3, 1), (3, 2), (3, 3)]
cells = ''.join(f'<div class="m" style="grid-row:{r + 1};grid-column:{c + 1}"><img src="m{i}.jpg"><b>{i + 1 if i < 6 else i + 16}</b></div>' for i, (r, c) in enumerate(pos))
cells += '<div class="t" style="grid-row:2/4;grid-column:2/4"><img src="tiles.jpg"></div>'
N = len(man)
CSS = f'''@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
@font-face{{font-family:Bit;font-weight:600;src:url({F}/bitter-latin-600-normal.woff2)}}
body{{margin:0;background:#f6e9df}}.c{{width:1080px;height:{{H}}px;background:#f6e9df;display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;padding:{{PAD}}}}
h1{{font:94px/1.0 Cap;color:#054689;margin:0 0 8px;text-align:center}}.k{{font:700 26px Bit;letter-spacing:5px;color:#c8325f}}
.s{{font:italic 31px PF;color:#062a55;margin:8px 0 26px}}
.g{{display:grid;grid-template-columns:repeat(4,{cell}px);grid-template-rows:repeat(4,{cell}px);gap:{gap}px}}
.m{{position:relative}}.m img,.t img{{width:100%;height:100%;object-fit:cover;border-radius:14px;display:block;box-shadow:0 6px 14px rgba(6,40,90,.14)}}
.m b{{position:absolute;left:8px;top:8px;background:rgba(255,255,255,.92);color:#054689;font:700 18px Bit;border-radius:20px;padding:3px 10px}}
.t img{{outline:8px solid #054689;outline-offset:-8px}}
.f{{margin-top:28px;text-align:center}}.p{{display:inline-block;background:#c8325f;color:#fff;font:700 27px Bit;padding:13px 30px;border-radius:40px}}
.code{{font:600 25px Bit;color:#062a55;margin-top:14px}}.wm{{height:44px;margin-top:16px}}'''
def page(h, pad):
    return (f'<html><head><meta charset="utf-8"><style>{CSS.replace("{H}", str(h)).replace("{PAD}", pad)}</style></head><body><div class="c">'
            f'<h1>{CC["name"]}</h1><div class="k">BY {CC["brand"].upper()}</div><div class="s">My top 12 mat matches</div>'
            f'<div class="g">{cells}</div><div class="f"><div class="p">Comment MATCH to see all {N}</div><div class="code">Code MAHJMATCH at {CC["brand"]}</div>'
            f'<img class="wm" src="{R}assets/brand/mahjmatchmaker-wordmark-notag.png"></div></div></body></html>')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    open(f'{W}/p.html', 'w').write(page(1350, '40px 48px')); pg.goto(f'file://{W}/p.html'); pg.wait_for_timeout(600)
    assert pg.evaluate("document.querySelector('.c').scrollHeight") <= 1350, 'overflows 1350'
    pg.screenshot(path=W + '/feed.png'); Image.open(W + '/feed.png').convert('RGB').resize((1080, 1350), Image.LANCZOS).save(OUT, quality=92)
    if STORY:   # 9:16, content inside the story safe band (top 250 / bottom 340 clear), no white boxes: same cream fills the frame
        pg.set_viewport_size({'width': 1080, 'height': 1920}); open(f'{W}/s.html', 'w').write(page(1920, '250px 48px 340px'))
        pg.goto(f'file://{W}/s.html'); pg.wait_for_timeout(600); pg.screenshot(path=W + '/story.png')
        Image.open(W + '/story.png').convert('RGB').resize((1080, 1920), Image.LANCZOS).save(STORY, quality=92)
    b.close()
print('top 12 (her order):', [f"{m['name']} ({m['brand']})" for m in TOP]); print(OUT, STORY or '')
