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
def get(c):
    u = (U[str(c)] or B) + f'mc/{c}.webp'
    return c, urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
with cf.ThreadPoolExecutor(8) as ex: BL = dict(ex.map(get, cs))
for n, k in K.items():
    f = D['mats'][k]['f']; ab = BL[int(f.split('/')[1].split('.')[0]) // 12]; L = struct.unpack('<I', ab[-4:])[0]; H = json.loads(ab[-4 - L:-4])
    if f not in H: print('MISSING', n, k); continue
    p, l = H[f]; im = Image.open(io.BytesIO(ab[p:p + l])); im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); bg.save(f'{O}/{n}.jpg', quality=95); print(n, im.size)
