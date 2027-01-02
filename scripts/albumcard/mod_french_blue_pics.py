#!/usr/bin/env python3
"""Mod French Blue pictures for the profile slides: the tile row, two extra face cut-outs, and the table views (close-up tile circle, clean crop). Usage: mod_french_blue_pics.py <captures dir> <outdir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
T, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); C = 'assets/tiles/faces/mod-french-blue/clean/'
ph = Image.open('assets/launches/peace-love-mod-french-blue/02.jpg').convert('RGB'); k = 1512 / 1500
at = lambda x0, y0, x1, y1: ph.crop((int(456 + x0 * k), int(160 + y0 * k), int(456 + x1 * k), int(160 + y1 * k)))   # coordinates read off a 1500-wide view of the photo
def mask(w, h, r):
    m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255); return m.resize((w, h), Image.LANCZOS)
for n, b in {'dragon-red-martini': (1334, 218, 1470, 403), 'bam-1-bird': (23, 428, 155, 608), 'wind-east': (152, 842, 288, 1027)}.items(): at(*b).resize((300, 400), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2)).save(f'{C}{n}.png')
row = ['bam-1-bird', 'joker-smiley', 'dragon-green-martini', 'flower-red', 'joker-record', 'dot-5', 'joker-checkered-heart', 'flower-lemon-daisy', 'joker-mushroom', 'wind-east', 'joker-sunglasses', 'dragon-red-martini']
W, H, g = 360, 472, 14; S = Image.new('RGB', (6 * (W + g) + g, 2 * (H + g) + g), '#d9e9f6'); sh = Image.new('L', S.size, 0)
for i, n in enumerate(row):
    x, y = g + i % 6 * (W + g), g + i // 6 * (H + g); sh.paste(120, (x + 2, y + 6, x + W - 2, y + H + 7))
S.paste('#4f7fa8', mask=sh.filter(ImageFilter.GaussianBlur(6)))
for i, n in enumerate(row):
    a = Image.open(f'{C}{n}.png').convert('RGB'); x, y = g + i % 6 * (W + g), g + i // 6 * (H + g); a = a.crop((4, 6, 296, 394)).resize((W, H), Image.LANCZOS); S.paste(a, (x, y), mask(W, H, 26))
S.save(f'{O}/tiles-row.jpg', quality=95)
d = 618; disc = at(227, 455, 807, 1035).resize((d, d), Image.LANCZOS); dm = Image.new('L', (d * 3, d * 3), 0); ImageDraw.Draw(dm).ellipse((0, 0, d * 3 - 1, d * 3 - 1), fill=255); dm = dm.resize((d, d), Image.LANCZOS)
PL = {'squad', 'cherries', 'bloom', 'red', 'fbc'}   # Peace Love's own mat photos sit in a grey tray: crop to the mat, lift the name tag
for f in os.listdir(T):
    if not f.endswith('.png') or '_app' in f: continue
    n = f[:-4]; i = Image.open(f'{T}/{f}').convert('RGB').crop((240, 1000, 1940, 2700)); i.paste(disc, (1288 - d // 2, 1298 - d // 2), dm)
    if n in PL:   # the mat ends at y 1597 with the tile circle and name tag hanging past it: carry the mat down behind them
        px = i.load(); w = next(x for x in range(200, 560) if min(px[x, 1582]) < 235 and all(min(px[x, y]) < 246 for y in range(1550, 1615, 8)))
        edge = px[1622, 1560]
        for y in range(1572, 1648):
            for x in range(52, 1628):
                if (x - 1288) ** 2 + (y - 1298) ** 2 < 325 ** 2: continue
                if 56 <= x <= w + 1 and 1527 <= y <= 1637 and not ((x < 82 or x > w - 24) and y > 1612 and ((x - (82 if x < 82 else w - 24)) ** 2 + (y - 1612) ** 2) > 24 ** 2): continue
                if x > 1000:   # right of the circle: the mat's own corner colour
                    if y > (1613 if x < 1332 else 1594): px[x, y] = edge
                elif 346 <= x <= 1330:
                    if y > 1613: px[x, y] = px[336, 1560 - (y - 1613)] if w < 330 else px[54, 1500]
                else: px[x, y] = px[x, 1571 - (y - 1572)] if not 52 <= x <= w + 2 else px[54 if x < w else w + 4, 1500]
        i = i.crop((52, 40, 1628, 1640))
    else: i = i.crop((28, 40, 1652, 1660))
    i.save(f'{O}/{n}.jpg', quality=94)
a = Image.open(f'{T}/squad_app.png').convert('RGB'); s = Image.open('assets/social/sunday-blues-launch/app-screen-new-tiles.jpg').convert('RGB'); a = a.resize((1404, int(a.height * 1404 / a.width)), Image.LANCZOS); top = 168; s2 = Image.new('RGB', s.size, '#fff'); s2.paste(a, (0, top)); s2.paste(s.crop((0, 0, 1404, top)), (0, 0)); s2.save(f'{O}/app-screen.jpg', quality=93)

os.makedirs(C + '../card', exist_ok=True)   # rounded, with room for the shadow, for the faces slide
for n in row:
    a = Image.open(f'{C}{n}.png').convert('RGB').crop((5, 7, 295, 393)).resize((450, 600), Image.LANCZOS); t = Image.new('RGBA', (507, 676), (0, 0, 0, 0)); t.paste(a, (28, 38), mask(450, 600, 34)); t.save(f'{C}../card/{n}.png')
