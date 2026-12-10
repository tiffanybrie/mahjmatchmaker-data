#!/usr/bin/env python3
"""Year of the Goat launch kit: the pictures the carousel and middle post are built from, at full sharpness (Dec 10 2026, creative review).
Everything comes from Oh My Mahjong's own originals (assets/launches/oh-my-mahjong-year-of-the-goat-collection, 3,900-4,800px) and the
full-resolution faces|backs split (assets/tiles/goat-dec09/build_split_hires.py). Writes into assets/social/year-of-the-goat-launch/:
  intro/her-colors-split-crop.jpg   the split for 'Her colors' (was a 700px-tall file shown enlarged)
  intro/52-shades-faces.jpg         the faces, six across by five down, big enough to read the art
  intro/wood-dovetail.jpg           the dovetail joint close up (new slide: why she matches everything)
  intro/omm-21.png                  all 21 of her Oh My Mahjong matches in HER order around the tiles (new slide)
  field/<brand>-<mat>.jpg           her Top 12 mats, each with the tile circle (sharper, larger circle so the tiles read against the mat)
Usage: python3 scripts/social/tileprofile/goat_kit_assets.py"""
import os, re, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; O = R + f'assets/social/{KEY}-launch/'; G = R + 'assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-'
L = R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/'
spec = json.load(open(R + f'scripts/albumcard/specs/{KEY}_dec09.json'))['mats']; yr = [m for m in spec if not m.get('holiday')]
omm, non = yr[:21], yr[21:]; assert omm[0]['name'] == 'Year of the Goat' and all(m['brand'] in ('Oh My Mahjong', 'LoveShackFancy') for m in omm)
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and')).strip('-')
def trim(m, size):
    im = Image.open(R + m['img']).convert('RGB')
    if m.get('box'): im = im.crop(tuple(m['box']))
    a = np.asarray(im).astype(int); bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
    d = np.abs(a - bg).sum(2) > 45; rows = np.where(d.mean(1) > .08)[0]; cols = np.where(d.mean(0) > .08)[0]
    if len(rows) > 10 and len(cols) > 10 and not m.get('box'): im = im.crop((cols.min(), rows.min(), cols.max() + 1, rows.max() + 1))
    w, h = im.size; s = min(w, h)
    return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((size, size), Image.LANCZOS)
def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); im = im.convert('RGBA'); im.putalpha(m); return im
# Her colors split, same crop as before (the middle 830/1068 of the split)
sp = Image.open(G + 'split-5x5@2x.jpg'); k = sp.width / 1068
sp.crop((round(119 * k), 0, round(949 * k), sp.height)).save(O + 'intro/her-colors-split-crop.jpg', quality=92)
# 52 shades: the faces, 6 across x 5 down
K = 3948 / 1946.0; ya = Image.open(L + '08-Tile_Yoga_a.jpg').convert('RGB')
ya.crop((round(272 * K), round(553 * K), round((272 + 6 * 138 + 2) * K), round((553 + 5 * 183 + 3) * K))).resize((1496, 1656), Image.LANCZOS).save(O + 'intro/52-shades-faces.jpg', quality=92)
# the dovetail joint, close
Image.open(L + '10-year-of-the-goat-collection-9795751.jpg').convert('RGB').crop((1300, 1750, 3100, 3675)).resize((1496, 1600), Image.LANCZOS).save(O + 'intro/wood-dovetail.jpg', quality=92)
# Top 12 field images: mat + tile circle
circ = Image.open(G + 'circle@2x.jpg').convert('RGB')
def field(m, out, S=1200, D=470):
    im = trim(m, S).convert('RGBA'); c = circ.resize((D * 2, D * 2), Image.LANCZOS); mk = Image.new('L', (D * 2, D * 2), 0); ImageDraw.Draw(mk).ellipse((0, 0, D * 2 - 1, D * 2 - 1), fill=255)
    ring = Image.new('RGBA', ((D + 28) * 2, (D + 28) * 2), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, ring.width - 1, ring.height - 1), fill=(255, 255, 255, 255)); ring.paste(c, (28, 28), mk)
    ring = ring.resize((D + 28, D + 28), Image.LANCZOS); x = S - ring.width - 26; y = S - ring.height - 26
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((x + 4, y + 14, x + ring.width + 4, y + ring.height + 14), fill=(30, 15, 40, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(16)))
    im.alpha_composite(ring, (x, y)); im.convert('RGB').save(out, quality=92)
for m in omm[:6] + non[:6]: field(m, O + f"field/{slug(m['brand'])}-{slug(m['name'])}.jpg")
# all 21 OMM matches around the tiles: 5 x 5 cells, the tiles take the first 2 x 2, the mats follow in her order
C, GAP = 280, 24; Wd = 5 * C + 4 * GAP; cv = Image.new('RGBA', (Wd, Wd), (0, 0, 0, 0)); dr = ImageDraw.Draw(cv)
B = 2 * C + GAP; t = circ.resize((B, B), Image.LANCZOS); cv.alpha_composite(rounded(t, 30), (0, 0)); dr.rounded_rectangle((0, 0, B - 1, B - 1), 30, outline=(5, 70, 137, 255), width=12)
cells = [(r, c) for r in range(5) for c in range(5) if not (r < 2 and c < 2)]
font = ImageFont.truetype(R + 'assets/fonts/Caprasimo.ttf', 34)
for i, (m, (r, c)) in enumerate(zip(omm, cells)):
    x, y = c * (C + GAP), r * (C + GAP); cv.alpha_composite(rounded(trim(m, C), 24), (x, y))
    s = str(i + 1); w = dr.textlength(s, font=font); dr.rounded_rectangle((x + 12, y + 12, x + 12 + max(52, w + 28), y + 62), 25, fill=(255, 255, 255, 240)); dr.text((x + 12 + (max(52, w + 28) - w) / 2, y + 16), s, font=font, fill=(5, 70, 137, 255))
cv.save(O + 'intro/omm-21.png')
print('ok', [m['name'] for m in omm])
