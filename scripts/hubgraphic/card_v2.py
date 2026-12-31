#!/usr/bin/env python3
"""PARTNER CARD v2 (Tiffany Dec 31 2026 2:28-2:37am). The logo card on /mahjong-discount-codes and /brand-watch.
- BUILT FROM THE LIVE HUB LIST: brands = config/brand-watch-codes.json (scripts/watch/brand_watch_codes.py reads the live codes hub).
  A hub brand with no logo in config/partner-card-logos.json STOPS the build ("Bloomjong got a page, got a code ... but this card didn't change").
- 2160x2700 so small type is sharp ("the code text is not sharp"); brand suite: white ground, wheel colours, fretwork corners, main logo.
- The favicon's two tile hearts ("Two little tile hearts in love"), not flat hearts.
- EVEN ROWS: the big four lead one row; everyone else gets the same cell, 6 across. No brand is shrunk to fit a crowded row and
  no brand gets a row to itself ("Charleston Mahjong Club is too small ... you've let Mahjong Studios shine on the bottom row").
Usage: card_v2.py OUT.jpg   -> also writes OUT.json (the brands on the card, read by scripts/checks/partner_card_check.py)."""
import json, sys, os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
OUT = sys.argv[1]
brands = [b['brand'] for b in json.load(open(R + 'config/brand-watch-codes.json'))['brands']]
L = json.load(open(R + 'config/partner-card-logos.json'))['logos']
miss = [b for b in brands if b not in L or not os.path.exists(R + 'assets/brand/partner-logos/card/' + L[b]['file'])]
if miss: sys.exit('card_v2: NO LOGO FILE for %s. Add it to assets/brand/partner-logos/card/ + config/partner-card-logos.json, then build.' % ', '.join(miss))
BIG = [b for b in ('Oh My Mahjong', 'Bam Bird Boutique', 'Miss Mahjong', 'My Fair Mahjong') if b in brands]
rest = [b for b in brands if b not in BIG]
W, H = 2160, 2700; NAVY = (29, 69, 132); ROSE = (214, 96, 140)
WHEEL = ['e5534b', 'f28a6a', 'f5a03d', 'f4cd4b', 'b9cf5c', '57b06f', '2fb0a2', '5fb4e6', '2f6fc4', '7f6bcb', 'c67cc4', 'f56c8c']
c = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(c)
F = lambda n, s: ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf' % n, s)
def spaced(txt, y, font, fill, sp):
    w = sum(d.textlength(ch, font=font) + sp for ch in txt) - sp; x = (W - w) / 2
    for ch in txt: d.text((x, y), ch, font=font, fill=fill); x += d.textlength(ch, font=font) + sp
# header: main logo + the favicon's two tile hearts
logo = Image.open(R + 'assets/brand/mahjmatchmaker-wordmark-notag.png').convert('RGBA'); k = 980 / logo.width
logo = logo.resize((980, int(logo.height * k)), Image.LANCZOS)
fav = Image.open(R + 'assets/brand/favicon-tile-hearts-256.png').convert('RGBA').resize((236, 236), Image.LANCZOS)
# Tiffany Dec 31 2:50am: the tagline sat off centre from the logo and "it all feels too separated". The logo is centred on the card,
# the tagline is centred under it, and the tile hearts tuck in at the logo's right end as part of the same mark.
lx = (W - (logo.width + 186)) // 2; ly = 196      # logo + tucked tiles are one mark, centred on the card
c.paste(logo, (lx, ly), logo); fav = fav.resize((200, 200), Image.LANCZOS); c.paste(fav, (lx + logo.width - 6, ly - 74), fav)
_cx = lx + logo.width / 2
def spaced_at(txt, y, font, fill, sp, cx):
    w = sum(d.textlength(ch, font=font) + sp for ch in txt) - sp; x = cx - w / 2
    for ch in txt: d.text((x, y), ch, font=font, fill=fill); x += d.textlength(ch, font=font) + sp
spaced_at('MATCHING MAHJONG TILES, MATS & RACKS', 372, F('Medium', 40), NAVY, 9, W / 2)
# wheel stripe under the header and above the footer
def stripe(y, h=14):
    sw = (W - 300) / 12
    for i, col in enumerate(WHEEL): d.rectangle((150 + i * sw, y, 150 + (i + 1) * sw, y + h), fill=tuple(int(col[j:j + 2], 16) for j in (0, 2, 4)))
stripe(500)
# fretwork corners around the logo field
fr = Image.open(R + 'assets/social/mat-maker/fretwork-frame-rainbow.png').convert('RGBA'); cs = 470; FS = 210; x0, y0, x1, y1 = 60, 540, W - 60, 2328
for (sx, sy, px, py) in ((0, 0, x0, y0), (fr.width - cs, 0, x1 - FS, y0), (0, fr.height - cs, x0, y1 - FS), (fr.width - cs, fr.height - cs, x1 - FS, y1 - FS)):
    t = fr.crop((sx, sy, sx + cs, sy + cs)).resize((FS, FS), Image.LANCZOS); c.paste(t, (px, py), t)
def place(name, cx, cy, bw, bh, area):
    im = Image.open(R + 'assets/brand/partner-logos/card/' + L[name]['file']).convert('RGBA')
    s = min((area / (im.width * im.height)) ** 0.5, bw / im.width, bh / im.height)      # same visual weight for every logo, inside its box
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c.paste(im, (round(cx - im.width / 2), round(cy - im.height / 2)), im); return s
gx0, gx1 = 215, W - 215; top = 600; scale = {}
asp = lambda n: L[n]['w'] / L[n]['h']
def row(names, y, h, area, pad):
    # a long thin logo gets a wider cell and a square one a narrower cell, so every logo reads at about the same weight
    wt = [min(max(asp(n), 0.8), 4.2) ** 0.5 for n in names]; span = (gx1 - gx0) * (len(names) / max(len(names), row.full)); x = gx0 + ((gx1 - gx0) - span) / 2
    for n, w in zip(names, wt):
        cw = span * w / sum(wt); scale[n] = place(n, x + cw / 2, y + h / 2, cw - pad, h - 46, area); x += cw
row.full = len(BIG); row(BIG, top, 300, 110000, 80)
cols = 6; rows = -(-len(rest) // cols); gy0 = top + 300 + 24; rh = (2300 - gy0) / rows; row.full = cols
# Every row gets the same mix of long and compact logos (dealt by shape), so no row is crowded and no row is roomy.
_by = sorted(rest, key=lambda n: (-asp(n), n)); R_ = [[] for _ in range(rows)]
for i, n in enumerate(_by): R_[(i % rows) if (i // rows) % 2 == 0 else rows - 1 - (i % rows)].append(n)
QUIET = ('Mahjong Studios',)      # Tiffany Dec 31: never the most prominent brand; never the first or the last row
for q in QUIET:
    for ri in (0, rows - 1):
        if q in R_[ri]:
            mid = rows // 2; j = R_[ri].index(q); R_[ri][j], R_[mid][j] = R_[mid][j], R_[ri][j]
for r, names in enumerate(R_):
    names = [names[i] for i in (0, 3, 1, 4, 2, 5) if i < len(names)]      # long, compact, long, compact ...
    row(names, gy0 + rh * r, rh, 40000, 50)
# footer
stripe(2350)
f1 = F('Medium', 62); f2 = F('Bold', 132)
t1 = 'ONE DISCOUNT CODE AT %d MAHJONG BRANDS' % len(brands); spaced(t1, 2396, f1 if False else F('Medium', 46), NAVY, 7)
w = d.textlength('MAHJMATCH', font=f2); d.text(((W - w) / 2, 2462), 'MAHJMATCH', font=f2, fill=ROSE)
c.save(OUT, quality=94, subsampling=0)
json.dump({'brands': brands, 'size': [W, H], 'upscaled': sorted(n for n, s in scale.items() if s > 1.05)}, open(os.path.splitext(OUT)[0] + '.json', 'w'), indent=1, ensure_ascii=False)
print('card_v2:', len(brands), 'brands;', 'logos enlarged past their file size:', sorted(n for n, s in scale.items() if s > 1.05) or 'none')
