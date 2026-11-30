"""FYM 1.24.8: gate [105] 'partner brands with no logo on the opening screen'. Brewtifully (new tile set Swirl in this
release) and Noli June (missing since 1.24.x) get their logo tile, made the way builder/fym_fix_oct30_logos.py makes them:
content trimmed (not transparent, not near-white), fitted to 360x150, webp q88. Both go into BLORD just before
'Splash of Color' (end of the partner logos; the page puts any partner before any non-partner anyway).
usage: python3 logo1248.py <index.html>   (edits in place; refuses if BLOGO/BLORD not found)"""
import sys, os, re, io, json, base64
from PIL import Image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
FILES = {'Brewtifully': 'assets/brand/partner-logos/brewtifully.png',   # shop.brewtifully.com header logo, Nov 30
         'Noli June': 'assets/brand/partner-logos/noli-june.png'}
BOX = (360, 150)
def tile(im):
    im = im.convert('RGBA'); px = im.load(); W, H = im.size; xs, ys = [], []
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a > 24 and not (r > 240 and g > 240 and b > 240): xs.append(x); ys.append(y)
    if xs: im = im.crop((min(xs), min(ys), max(xs) + 1, max(ys) + 1))
    s = min(BOX[0] / im.width, BOX[1] / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    o = io.BytesIO(); im.save(o, 'WEBP', quality=88, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(o.getvalue()).decode()
P = sys.argv[1]; h = open(P).read()
mb = re.search(r'const BLOGO=(\{.*?\});const BLORD=(\[.*?\]);', h); assert mb, 'BLOGO/BLORD not found'
BL, BO = json.loads(mb.group(1)), json.loads(mb.group(2))
for mk, f in FILES.items():
    if mk in BL: print('already has', mk); continue
    BL[mk] = tile(Image.open(REPO + f))
    if mk not in BO: BO.insert(BO.index('Splash of Color') if 'Splash of Color' in BO else len(BO), mk)
    print('logo added:', mk, len(BL[mk]))
h = h.replace(mb.group(0), 'const BLOGO=' + json.dumps(BL, ensure_ascii=False) + ';const BLORD=' + json.dumps(BO, ensure_ascii=False) + ';', 1)
open(P, 'w').write(h)
