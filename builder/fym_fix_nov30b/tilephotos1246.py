"""FYM 1.24.6 (Tiffany Nov 30 4:57pm): (1) Juniper's small tile photo (the 'Tiles' box, shortlist, sheet) was a scattered cut-out while its
big photo is the album pile: the small photo is now the same pile (centre square of the album photo), like every other album set.
(2) Dandy's photo had a cream circle baked in (an old circle-cropped file), so the app's own circle crop showed a ring: now the square
inside that circle, from the album photo (the only clean Dandy source; OMM retired the set). Usage: python3 tilephotos1246.py <index.html>"""
import sys, json, io, base64, re
from PIL import Image
R = __file__.rsplit('/builder/', 1)[0] + '/'
p = sys.argv[1]; h = open(p).read()
i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
def du(im, q, fmt='WEBP'):
    b = io.BytesIO(); im.save(b, fmt, quality=q); return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()
new = {}
def sq(im, frac=1.0):
    W, H = im.size; s = int(min(W, H) * frac); x, y = (W - s) // 2, (H - s) // 2; return im.crop((x, y, x + s, y + s))
jun = next(s for s in D['sets'] if s['slug'] == 'juniper'); tj = D['tiles'][jun['tile']]
im = Image.open(R + 'assets/tiles/album/juniper.jpg').convert('RGB'); t = sq(im).resize((300, 300), Image.LANCZOS)
new['p1246juniper'] = du(t, 72); tj['pile'] = 'p1246juniper'
dan = next(s for s in D['sets'] if s['slug'] == 'dandy'); td = D['tiles'][dan['tile']]
im = Image.open(R + 'assets/tiles/album/dandy.jpg').convert('RGB'); c = sq(im, 0.70)
td['full'] = du(c.resize((560, 560), Image.LANCZOS), 86, 'JPEG'); new['p1246dandy'] = du(c.resize((300, 300), Image.LANCZOS), 72); td['pile'] = 'p1246dandy'
td.pop('cf', None)
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
a = '<!--racks119mm-->'; assert h.count(a) == 1
h = h.replace(a, '<script>window.IMG=Object.assign(window.IMG||{},' + json.dumps(new) + ');</script>' + a)
h = re.sub(r'Find Your Mat-ch 1\.\d+\.\d+', 'Find Your Mat-ch 1.24.6', h, count=1)
open(p, 'w').write(h); print('ok')
