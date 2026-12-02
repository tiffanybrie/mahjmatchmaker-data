"""FYM 1.25.7 (Dec 2): Bird Bam Tiles Pink Acrylic Scalloped Racks & Pushers ($160). Photo = cut-out (colour mask, PIL/numpy)
from the brand's own listing photo 01 (racks laid on their Grandmillennial mat); looked at on white + navy Dec 2 (rule 6b).
c:false (several racks, not a single clean rack): no Table view overlay, like the other c:false racks. Blue + Clear held:
translucent acrylic on a patterned mat cannot be cut cleanly and there is no white-background photo (OVERDUE).
Inline image only (IMG['rk1257...'], 700px). Usage: python3 racks1257_birdbam.py <build_dir>"""
import sys, os, io, json, base64
from PIL import Image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
B = sys.argv[1]; P = B + '/index.html'; h = open(P).read()
i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
R = D['racks']; TV = D['tv']
k = 'birdbamtiles.com/pink-acrylic-scalloped-racks-pushers-set-of-4'; handle = k.split('/')[1]
im = Image.open(REPO + 'assets/racks/birdbam/pink-acrylic-scalloped.png').convert('RGBA')
if im.width > 700: im = im.resize((700, round(im.height * 700 / im.width)), Image.LANCZOS)
b = io.BytesIO(); im.save(b, 'WEBP', quality=84, method=6)
IMG = {'rk1257bbpink': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()}
R[k] = {'n': 'Bird Bam Tiles Pink Scalloped Acrylic', 'bn': 'Bird Bam Tiles', 'b': 'Bird Bam Tiles',
        'u': f'https://birdbamtiles.com/discount/MAHJMATCH?redirect=%2Fproducts%2F{handle}',
        'u0': f'https://birdbamtiles.com/products/{handle}', 'dc': 'https://mahjmatchmaker.com/bird-bam-tiles-discount-code',
        'pa': True, 'nc': False, 'rt': False, 'c': False, 'ml': False, 'sk': True, 'hx': '#f08c84', 'rf': ['pink'], 'rs': {'pink': 1.8},
        'pq': 4, 'len': 20.0, 'add': 'dec02-v1257', 'im': 'rk1257bbpink'}
SIB = 'missmahjong.com/peach-sorbet-scalloped-acrylic-racks'
for f in ('fin', 'rt'):
    if f in TV and SIB in TV[f]: TV[f][k] = TV[f][SIB]
TV.setdefault('price', {})[k] = [160.0, 144.0, 1]
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
mark = '<!--racks1257-->'
if mark in h: a0 = h.index(mark); a1 = h.index('</script>', a0) + 9; h = h[:a0] + h[a1:]
import re
a = [m.group(0) for m in re.finditer(r'<script src="[^"]*thumbs\d*\.js"></script>', h)][-1]
h = h.replace(a, a + mark + '<script>window.IMG=Object.assign(window.IMG||{},' + json.dumps(IMG, separators=(',', ':')) + ');</script>', 1)
open(P, 'w').write(h); print('racks1257: added', R[k]['n'])
