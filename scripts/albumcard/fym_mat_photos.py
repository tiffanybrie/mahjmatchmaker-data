"""Full-size mat photos straight from the live Find Your Mat-ch app (Jan 1 2027), so any album can be redrawn in minutes.
usage: fym_mat_photos.py <index.html (full)> <out dir> <keys.json: {out name: app mat key}>"""
import re, sys, json, subprocess, urllib.request, struct, os, io, concurrent.futures as cf
from PIL import Image
h = open(sys.argv[1]).read(); O = sys.argv[2]; os.makedirs(O, exist_ok=True); K = json.load(open(sys.argv[3]))
i = h.index('const D=') + 8; D, _ = json.JSONDecoder().raw_decode(h[i:])
a = h.index('fetch((c>=', h.index('function loadMC(f)')) + 6; b = h.index("+'mc/'+c+'.webp')", a); EXPR = h[a:b]
B = json.load(urllib.request.urlopen('https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/fym-site-preview/site-app/live.json', timeout=40))['base'] if len(sys.argv) < 5 else sys.argv[4]
cs = sorted({int(D['mats'][k]['f'].split('/')[1].split('.')[0]) // 12 for k in K.values()})
U = json.loads(subprocess.run(['node', '-e', 'const f=c=>' + EXPR + ';console.log(JSON.stringify(Object.fromEntries(' + json.dumps(cs) + '.map(c=>[c,f(c)]))))'], capture_output=True, text=True).stdout)
def raw(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
def get(c):
    for u in ((U[str(c)] or B) + f'mc/{c}.webp', B + f'mc/{c}.json'):
        try: return c, raw(u)
        except Exception: pass
    return c, None
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../fym/auto'))
from common import cfg_span
import base64
CFG, _, _ = cfg_span(h); CH = {}
def chunk(t):   # photos the nightly releases added live in the page's own chunk files
    e = CFG['idx'].get(t)
    if not e: return None
    n = CFG['cn'][e[0]]; b, f = (n[0][0] if isinstance(n[0], list) else n[0], n[1]) if isinstance(n, list) else (CFG['bases'][0], n)
    if (b, f) not in CH: CH[(b, f)] = json.loads(raw(b + f))
    return base64.b64decode(CH[(b, f)][t].split(',', 1)[1]) if t in CH[(b, f)] else None
def photo(f):
    m = re.search(r'MC\["' + re.escape(f) + r'"\]="data:image/([^"]*)"', h)
    if m:
        t = re.search(r'data-fym=%27(\w+)', m.group(1))
        return chunk(t.group(1)) if t else base64.b64decode(m.group(1).split(',', 1)[1])
    ab = BL.get(int(f.split('/')[1].split('.')[0]) // 12)
    if not ab: return None
    if ab[:1] == b'{': return base64.b64decode(json.loads(ab)[f].split(',', 1)[1]) if f in json.loads(ab) else None
    L = struct.unpack('<I', ab[-4:])[0]; H = json.loads(ab[-4 - L:-4])
    return ab[H[f][0]:H[f][0] + H[f][1]] if f in H else None
with cf.ThreadPoolExecutor(8) as ex: BL = dict(ex.map(get, cs))
for n, k in K.items():
    try: b = photo(D['mats'][k]['f'])
    except Exception as e: b = None
    if not b: print('MISSING', n, k); continue
    im = Image.open(io.BytesIO(b)).convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); bg.save(f'{O}/{n}.jpg', quality=95); print(n, im.size)
