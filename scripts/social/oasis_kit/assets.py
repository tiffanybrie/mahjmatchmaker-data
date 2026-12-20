#!/usr/bin/env python3
"""Oasis launch kit, round 1 (Tiffany's FINAL wording, Dec 20 2026 12:00am: docs/social/oasis-copy.md). Template = the approved Year of the Goat
round-3/4 kit (scripts/social/goat_r2/). Step 1: cut every picture the carousel, story and middle post need, from the brands' OWN photos.
  - tile faces: each tile cut from Oh My Mahjong's 4,900px faces layout (01-Tile_Oasis_24MP_Shopify.jpg), rounded, never redrawn
  - pile (marbled jade backs + teal / pink layers): 05-Tile_Oasis_f.jpg; side view: 03-Tile_Oasis_c.jpg; the row on a rack: 04-Tile_Oasis_d.jpg
  - her official pair: Oh My Mahjong's Starling mat photos (assets/launches/starling-mat)
  - mats: every mat of the album as a FULL mat square, in her order (manifest), with current / retired from the manifest
Out: assets/social/oasis-launch/r1/ (+ data.json). Match cards for the end card are resized into a scratch cache, never committed.
Usage: python3 scripts/social/oasis_kit/assets.py"""
import os, json
import numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'oasis'; A = R + f'assets/social/{KEY}-launch/r1/'; L = R + 'assets/launches/oasis-tiles/'; SM = R + 'assets/launches/starling-mat/'
for d in ('t', 'm', 'p'): os.makedirs(A + d, exist_ok=True)
CACHE = os.environ.get('OASIS_CACHE', '/home/claude/oasis1/cache/'); os.makedirs(CACHE + 'c', exist_ok=True)
def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, fill=255)
    im = im.convert('RGBA'); im.putalpha(m); return im
# ---------- 1. tile faces ----------
FA = Image.open(L + '01-Tile_Oasis_24MP_Shopify.jpg').convert('RGB')
X0, Y0, PW, PH, TW, TH = 572, 1196, 367.6, 502.0, 350, 484   # measured on the photo (see GRID check below)
def tile(c, r, name, w=360):
    x, y = X0 + PW * c, Y0 + PH * r; ins = 4
    im = FA.crop((round(x + ins), round(y + ins), round(x + TW - ins), round(y + TH - ins)))
    im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS); rounded(im, round(w * .10)).save(A + f't/{name}.png'); return name
for i in range(9): tile(i, 0, f'dot-{i+1}'); tile(i, 1, f'bam-{i+1}'); tile(i, 2, f'crak-{i+1}')
for i in range(8): tile(i, 3, f'flower-{i+1}')
for i, n in enumerate('NEWS'): tile(i, 4, f'wind-{n.lower()}')
for i in range(5): tile(4 + i, 4, f'joker-{i+1}')
tile(9, 0, 'dragon-soap'); tile(9, 1, 'dragon-green'); tile(9, 2, 'dragon-pink')
# ---------- 2. pile, side view, row ----------
P5 = Image.open(L + '05-Tile_Oasis_f.jpg').convert('RGB'); P5.resize((1600, 2000), Image.LANCZOS).save(A + 'p/pile.jpg', quality=90)
s = min(P5.size); P5.crop((0, 400, s, 400 + s)).resize((1300, 1300), Image.LANCZOS).save(A + 'p/pile-sq.jpg', quality=90)
P3 = Image.open(L + '03-Tile_Oasis_c.jpg').convert('RGB'); P3.resize((1600, 1600), Image.LANCZOS).save(A + 'p/side-view.jpg', quality=90)
P4 = Image.open(L + '04-Tile_Oasis_d.jpg').convert('RGB'); P4.resize((1600, 1600), Image.LANCZOS).save(A + 'p/row.jpg', quality=90)
for src, out in (('01-Matt_Starling_a.jpg', 'starling.jpg'), ('02-Matt_Starling_b.jpg', 'starling-with-oasis.jpg')):
    Image.open(SM + src).convert('RGB').resize((1400, 1400), Image.LANCZOS).save(A + 'p/' + out, quality=90)
# ---------- 3. mats (full mats, her order) + match cards ----------
man = json.load(open(R + f'assets/cards/{KEY}/manifest.json'))['cards']
spec = {m['name']: m for m in json.load(open(R + 'scripts/albumcard/specs/oasis_nov24.json'))['mats']}
def trim_white(im):
    a = np.asarray(im.convert('RGB')).astype(int); nw = ~((a.min(2) > 238) & ((a.max(2) - a.min(2)) < 12))
    rows = nw.mean(1) > .5; cols = nw.mean(0) > .5; ys = np.where(rows)[0]; xs = np.where(cols)[0]
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)) if len(ys) and len(xs) else im
def hue(col):
    import colorsys; h, s, v = colorsys.rgb_to_hsv(*[c / 255 for c in col]); return h * 360, s, v
D = []
for c in man:
    n = c['order']; m = spec[c['mat']]; im = trim_white(Image.open(R + m['img']).convert('RGB'))
    im.resize((560, 560), Image.LANCZOS).save(A + f'm/{n:02d}.jpg', quality=86)
    a = np.asarray(im.resize((48, 48))).reshape(-1, 3).astype(float); sat = a.max(1) - a.min(1); col = a[sat >= np.percentile(sat, 55)].mean(0)
    # share of clearly green and clearly pink pixels (for the "bring out my greens / make my pinks blush" card: picked by measurement, shown by sight)
    import colorsys
    hs = np.array([colorsys.rgb_to_hsv(*(p / 255)) for p in a]); gr = float(((hs[:, 0] > .22) & (hs[:, 0] < .50) & (hs[:, 1] > .25)).mean()); pk = float((((hs[:, 0] > .83) | (hs[:, 0] < .02)) & (hs[:, 1] > .18) & (hs[:, 2] > .55)).mean())
    cp = CACHE + f'c/{n:02d}.jpg'
    if not os.path.exists(cp): Image.open(R + f'assets/cards/{KEY}/' + c['file']).convert('RGB').resize((864, 1080), Image.LANCZOS).save(cp, quality=90)
    D.append({'n': n, 'mat': c['mat'], 'brand': c['brand'], 'group': c['group'], 'retired': bool(c['retired_mat']), 'holiday': bool(c['holiday']), 'partner': bool(c['partner']),
              'img': f'm/{n:02d}.jpg', 'col': '#%02x%02x%02x' % tuple(int(v) for v in col), 'green': round(gr, 3), 'pink': round(pk, 3)})
OMM = [d['n'] for d in D if d['brand'] == 'Oh My Mahjong' and not d['holiday']]; HOL = [d['n'] for d in D if d['holiday']]; OTHER = [d['n'] for d in D if d['n'] not in OMM and not d['holiday']]
data = {'mats': D, 'omm': OMM, 'other': OTHER, 'holiday': HOL, 'counts': {'all': len(D), 'omm': len(OMM), 'other': len(OTHER), 'holiday': len(HOL), 'non_holiday': len(D) - len(HOL),
        'omm_current': sum(1 for d in D if d['n'] in OMM and not d['retired']), 'omm_retired': sum(1 for d in D if d['n'] in OMM and d['retired']), 'brands': len({d['brand'] for d in D}), 'other_brands': len({d['brand'] for d in D if d['n'] in OTHER})}}
json.dump(data, open(A + 'data.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(data['counts']))
