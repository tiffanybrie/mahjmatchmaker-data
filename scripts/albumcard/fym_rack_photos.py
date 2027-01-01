"""The rack pictures exactly as Find Your Mat-ch shows them (Jan 1 2027), for comparing against the brand's own photo.
usage: fym_rack_photos.py <index.html (full)> <out dir> <keys.json: {out name: app rack key}>"""
import re, sys, json, urllib.request, urllib.parse, os, io, base64
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../fym/auto'))
from common import cfg_span
h = open(sys.argv[1]).read(); O = sys.argv[2]; os.makedirs(O, exist_ok=True); K = json.load(open(sys.argv[3]))
CFG, _, _ = cfg_span(h); CH = {}
def raw(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
def chunk(t):
    e = CFG['idx'].get(t)
    if not e: return None
    n = CFG['cn'][e[0]]; b, f = (n[0][0] if isinstance(n[0], list) else n[0], n[1]) if isinstance(n, list) else (CFG['bases'][0], n)
    if (b, f) not in CH: CH[(b, f)] = json.loads(raw(b + f))
    return CH[(b, f)].get(t)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:   # ask the app itself: rackSrc() is what every card uses
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + os.path.abspath(sys.argv[1])); pg.wait_for_timeout(5000)
    SRC = dict(zip(K.values(), pg.evaluate("ks=>ks.map(k=>{try{return String(rackSrc(k)||'')}catch(e){return ''}})", list(K.values())))); b.close()
def uri(k):
    s = SRC[k]; t = re.search(r'data-fym=(?:%27|\')(\w+)', s)
    return chunk(t.group(1)) if t else s
for n, k in K.items():
    s = uri(k)
    if not s or ',' not in s: print('MISSING', n, k); continue
    hd, b = s.split(',', 1)
    if 'base64' not in hd: print('DRAWN', n, k); open(f'{O}/{n}.svg', 'w').write(urllib.parse.unquote(b)); continue
    im = Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA'); im.save(f'{O}/{n}.png'); print(n, im.size)
