"""Rebuild Sunday Blues' own tile picture and put it everywhere it is used: 76 cards (from the clean card drawings in git 596cc5b5a), slides' tables, app files.
Usage: sunday_blues_tilepic.py <folder of clean cards> [folder of slide table pictures]"""
import json, glob, subprocess, sys
from PIL import Image, ImageDraw
CL, T = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None); P = 'assets/social/sunday-blues-launch/pile/sunday-blues-tiles-'
for l, w, h in (('wide', 2000, 880), ('round', 1200, 1200), ('inset', 1654, 1988), ('close', 1400, 1330)): subprocess.run([sys.executable, 'scripts/social/tileprofile/pile.py', f'{P}{l}.jpg', str(w), str(h), l], check=True)
D = 'assets/cards/sunday-blues/'; X0, Y0, R, W, H = 1333, 1184, 48, 827, 1030; new = Image.open(P + 'inset.jpg').convert('RGB'); s = max(W / new.width, H / new.height); nw = new.resize((round(new.width * s) + 1, round(new.height * s) + 1), 3); x, y = (nw.width - W) // 2, (nw.height - H) // 2; nw = nw.crop((x, y, x + W, y + H))
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 + 400, H * 4 + 400), R * 4, fill=255); m = m.resize((W, H), 3)
for c in json.load(open(D + 'manifest.json'))['cards']: im = Image.open(f"{CL}/{c['file']}").convert('RGB'); im.paste(nw, (X0, Y0), m); im.save(D + c['file'], quality=92, optimize=True)
new.resize((1032, 1241), 3).save('assets/tiles/album/sunday-blues-flat.jpg', quality=93)
d = 'config/fym-photo-fixes-dec29/'; rd = Image.open(P + 'round.jpg').convert('RGB'); rd.resize((300, 300), 3).save(d + 't-sunday-blues-flat.jpg', quality=90); rd.resize((360, 360), 3).save(d + 'card-sunday-blues-flat-circle.jpg', quality=90); Image.open(P + 'close.jpg').convert('RGB').resize((1000, 950), 3).save(d + 'card-sunday-blues-flat-full.jpg', quality=90)
c = Image.new('L', (1827, 1827), 0); ImageDraw.Draw(c).ellipse((0, 0, 1826, 1826), fill=255); c = c.resize((609, 609), 3)
for f in glob.glob(T + '/*.jpg') if T else []: im = Image.open(f).convert('RGB'); im.paste(rd.resize((609, 609), 3), (925, 929), c); im.save(f, quality=94)
S = 3; im = Image.open('assets/albums/fym-band/sunday-blues/screen-poster.jpg').convert('RGB').resize((468 * S, 1012 * S), 3); m = Image.new('L', im.size, 0); dr = ImageDraw.Draw(m)
for a, b, q, f in ((338, 426, 73.5, 255), (303, 362, 20.5, 0), (415, 473, 24.5, 0)): dr.ellipse([(a - q) * S, (b - q) * S, (a + q) * S, (b + q) * S], fill=f)
L = Image.new('RGB', im.size); L.paste(rd.resize((441, 441), 3), (793, 1057)); im.paste(L, (0, 0), m); im.paste(rd.crop((300, 200, 900, 920)).resize((126, 150), 3), (195, 1956)); im.save('assets/social/sunday-blues-launch/app-screen-new-tiles.jpg', quality=94)
