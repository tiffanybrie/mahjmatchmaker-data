#!/usr/bin/env python3
"""Miss Darling Tortoise pictures for the profile slides: tile row, face cut-outs, table views with the house-style tile circle. Usage: <captures dir> <outdir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
T, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); A = Image.open('assets/tiles/album/miss-darling-tortoise.jpg').convert('RGB'); C = 'assets/tiles/faces/miss-darling-tortoise/'; os.makedirs(C + 'card', exist_ok=True)
def mask(w, h, r):
    m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255); return m.resize((w, h), Image.LANCZOS)
X = [0, 241, 482, 723, 964]; Y = [0, 334, 668]; N = [['dot-1', 'dot-7b', 'soap', 'wind-north', 'flower-tulips'], ['bam-1-bird', 'bam-7', 'dragon-green-horse', 'wind-west', 'flower-vase'], ['crak-4', 'crak-8', 'dragon-red-horse', 'wind-east', 'joker-b']]
F = {n: A.crop((X[c] + 2, Y[r] + 2, X[c] + 234, Y[r] + 326)) for r, l in enumerate(N) for c, n in enumerate(l)}
for n, f in (('joker', 'joker-sunglasses'), ('soap', 'soap-greek-key'), ('dot-7', 'dot-7'), ('dragon-red-horse', 'flower-horse'), ('wind-west', 'wind-w')):
    i = Image.open(f'{C}clean/{f}.png').convert('RGBA'); w = Image.new('RGBA', i.size, '#fdfdfe'); w.alpha_composite(i); F[n] = w.convert('RGB')   # the sharper recut where there is one
B = [A.crop(b) for b in ((226, 1004, 468, 1329), (478, 1004, 720, 1329), (728, 1004, 970, 1329), (979, 1004, 1200, 1329))]
def tile(i, w, h, r): i = i.resize((w, h), Image.LANCZOS); return i.filter(ImageFilter.UnsharpMask(1.4, 60, 2)), mask(w, h, r)
for n, i in F.items():
    im, m = tile(i, 450, 600, 40); d = ImageDraw.Draw(im); t = Image.new('RGBA', (507, 676), (0, 0, 0, 0)); t.paste(im, (28, 38), m); ImageDraw.Draw(t).rounded_rectangle((28, 38, 477, 637), 40, outline='#dde2e8', width=3); t.save(f'{C}card/{n}.png')
row = [0, 'joker', 'dragon-red-horse', 'soap', 'crak-8', 'flower-tulips', 1, 2, 'bam-1-bird', 'dot-7', 'dragon-green-horse', 'wind-west', 'crak-4', 3]
W, H, g = 306, 440, 16; S = Image.new('RGB', (7 * (W + g) + g, 2 * (H + g) + g), '#d6dce3'); sh = Image.new('L', S.size, 0); at = lambda k: (g + k % 7 * (W + g), g + k // 7 * (H + g))
for k in range(14): x, y = at(k); sh.paste(150, (x + 2, y + 6, x + W - 2, y + H + 8))
S.paste('#7d8692', mask=sh.filter(ImageFilter.GaussianBlur(6)))
for k, n in enumerate(row): im, m = tile(B[n] if isinstance(n, int) else F[n], W, H, 28); S.paste(im, at(k), m)
S.save(f'{O}/tiles-row.jpg', quality=95)
d = 534; disc = A.crop((110, 235, 1090, 1215)).resize((d, d), Image.LANCZOS); m = Image.new('L', (d * 3, d * 3), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 3 - 1, d * 3 - 1), fill=255); m = m.resize((d, d), Image.LANCZOS)
for f in os.listdir(T):
    if not f.endswith('.png') or '_app' in f: continue
    i = Image.open(f'{T}/{f}').convert('RGB'); i.paste(disc, (1467 - d // 2, 2341 - d // 2), m); i.crop((382, 1258, 1780, 2660)).save(f'{O}/{f[:-4]}.jpg', quality=94)
a = Image.open(f'{T}/china_app.png').convert('RGB'); s = Image.open('assets/social/sunday-blues-launch/app-screen-new-tiles.jpg').convert('RGB'); a = a.resize((1404, int(a.height * 1404 / a.width)), Image.LANCZOS); s2 = Image.new('RGB', s.size, '#fff'); s2.paste(a, (0, 168)); s2.paste(s.crop((0, 0, 1404, 168)), (0, 0)); s2.save(f'{O}/app-screen.jpg', quality=93)
