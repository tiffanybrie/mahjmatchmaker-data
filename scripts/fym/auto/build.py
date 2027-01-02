#!/usr/bin/env python3
"""FYM auto release, step 2 of 4: BUILD (scripts/fym/auto/RUNBOOK.md).
Reads $FYM_AUTO_WORK/{build/index.html, build/c/rk.json, stock.json, candidates.json, decisions.json} and writes the next release folder
$FYM_AUTO_WORK/out/<fym-vXYY-Z>/ (index.html with V<n>PIN/ placeholders, c/rk.json, c/a<n>.json new photos, e.g. a12523.json, <tag>/ tile photos + wall patches)
plus summary.json (every change, for the What Went Into the App page and the ledgers).

decisions.json (written by the run after it LOOKS at sheets/*.jpg; one entry per candidate id):
  {"<id>": {"ok": true, "photo": "a", "cls": "A"|"C", "why": "<why C>", "hol": false, "name": "<display name, optional>",
            tiles only: "back": "#rrggbb", "back_photo": "b", "back_box": [x0, y0, x1, y1] (fractions of that photo, the tile backs; omit when no photo shows them),
            racks only: "rf": "wood|acrylic|clear|pearl|tortoise|solid|leather|<colour>", "pq": 4, "len": 20},
   "<id>": {"ok": false, "why": "<reason shown on the page>"}}
Usage: python3 scripts/fym/auto/build.py   -> prints NEW VERSION + counts; exit 1 on any refusal (nothing half-built is kept)."""
import os, re, sys, io, json, base64, hashlib, shutil, tempfile, subprocess, collections, datetime, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from PIL import Image, ImageOps
import numpy as np
from sklearn.cluster import KMeans
from skimage.color import rgb2lab, lab2rgb
sys.path.insert(0, REPO + 'scripts/colors'); sys.path.insert(0, REPO + 'scripts/checks')
_ba = open(REPO + 'scripts/colors/build_accents.py').read(); _ns = {'__file__': REPO + 'scripts/colors/build_accents.py', '__doc__': ''}
exec(compile(_ba[:_ba.index("\nout = {'by'")], 'build_accents(defs)', 'exec'), _ns); measure = _ns['measure']
from families import read_image
import material_words as MW

W = WORK; B0 = W + '/build'
RULES = jload(REPO + 'scripts/fym/auto/rules.json')
CAND = {c['id']: c for c in jload(W + '/candidates.json')['candidates']}
DEC = jload(W + '/decisions.json', {})
missing = [i for i, c in CAND.items() if not c['held'] and i not in DEC]
if missing: sys.exit(f'REFUSE: {len(missing)} candidates have no photo-check decision (decisions.json): ' + ', '.join(missing[:8]))
h, i, end, D = load(B0 + '/index.html'); OLDV = version(h); NEWV = bump(OLDV); FOLD = folder(NEWV); TAG = tag(NEWV)
CHN = 'a' + TAG.replace('auto', '') + '.json'   # unique per release: the gate dir merges every release's c/
NUM = NEWV.replace('.', ''); PIN = f'V{NUM}PIN/'; RAW = f'V{NUM}RAW/'
OUT = W + '/out/' + FOLD; shutil.rmtree(W + '/out', ignore_errors=True); os.makedirs(OUT + '/c'); os.makedirs(OUT + '/' + TAG)
T, M, S, TV, R = D['tiles'], D['mats'], D['sets'], D['tv'], D['racks']
RK = json.load(open(B0 + '/c/rk.json')); assert len(RK['rank']) == len(S) == len(RK['cr'])
for n_, s in enumerate(S): s['rank'] = RK['rank'][n_]; s['cr'] = RK['cr'][n_]
PCT = jload(REPO + 'config/fym-code-pct.json')['pct']
TODAY = now().date(); SUM = {'version': NEWV, 'previous': OLDV, 'date': TODAY.isoformat(), 'added': [], 'rejected': [], 'held': [], 'stock': [], 'notes': []}
TO = {'teal': 'blue', 'earthy': 'dark', 'brown': 'dark', 'gold': 'yellow'}


def webp_uri(im, q):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def jpg_uri(im, q=72):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def kmeans(im, k, minw, size, white):
    a = np.asarray(im.convert('RGB').resize(size)).astype(float).reshape(-1, 3) / 255; a = a[~(a.min(1) > white)]
    if len(a) < k * 4: a = np.asarray(im.convert('RGB').resize(size)).astype(float).reshape(-1, 3) / 255
    L = rgb2lab(a.reshape(-1, 1, 3)).reshape(-1, 3); km = KMeans(n_clusters=k, n_init=3, random_state=0).fit(L)
    cnt = np.bincount(km.labels_, minlength=k) / len(L); out = []
    for j in np.argsort(-cnt):
        if cnt[j] < minw: continue
        rgb = np.clip(lab2rgb(km.cluster_centers_[j].reshape(1, 1, 3)).reshape(3), 0, 1)
        out.append(['#%02x%02x%02x' % tuple(int(round(v * 255)) for v in rgb), round(float(cnt[j]), 3)])
    return out


def trim(im, tol=14):
    """crop plain white / near-white margins (store photos are often padded)"""
    g = np.asarray(im.convert('L')).astype(int); mask = g < 255 - tol
    if mask.sum() < 100: return im
    ys, xs = np.where(mask); pad = 4
    return im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)))


def photo(c, letter):
    n = 'abcdefgh'.index(letter); p = f"{W}/img/{c['id']}/{n}.jpg"; assert os.path.exists(p), (c['id'], letter); return Image.open(p).convert('RGB')


def pm(c, price):
    pct = PCT.get(c['brand']) or 0
    return [round(price, 2), round(price * (1 - pct / 100), 2), 1 if pct else 0]


def link(c):
    """the store's own affiliate link form, taken from an existing product of the same store"""
    tpl = next((o for coll in (M, T, R) for o in coll.values() if not o.get('hid') and not o.get('rt') and (o.get('pa') or o.get('bn') == c['brand']) and handle_of(o.get('u0') or o.get('u')) and nohost(handle_of(o.get('u0') or o.get('u'))[0]) == nohost(c['host']) and o.get('u')), None)
    if tpl is None:   # Dec 31: first products of a new partner (fym_seeds.py)
        sys.path.insert(0, REPO + 'scripts/fym/auto'); from fym_seeds import seed_templates
        tpl = seed_templates(REPO, set())[nohost(c['host'])]
    old = handle_of(tpl.get('u0') or tpl['u'])[1]; u = tpl['u']
    q = '?variant=' + str(c['variant']) if c.get('variant') else ''
    if '/discount/' in u and 'redirect=' in u:
        pre, red = u.split('redirect=', 1); red = urllib.parse.unquote(red)
        rp = urllib.parse.urlparse(red); qs = urllib.parse.parse_qs(rp.query); qs.pop('variant', None)
        path = re.sub(r'/products/[^/?#]+', '/products/' + c['handle'], rp.path, flags=re.I)
        qq = urllib.parse.urlencode({k: v[0] for k, v in qs.items()})
        newred = path + ('?' + (('variant=' + str(c['variant']) + ('&' if qq else '')) if c.get('variant') else '') + qq if (qq or c.get('variant')) else '')
        u2 = pre + 'redirect=' + urllib.parse.quote(newred, safe='')
    else:
        p = urllib.parse.urlparse(u); qs = urllib.parse.parse_qs(p.query); qs.pop('variant', None)
        if c.get('variant'): qs['variant'] = [str(c['variant'])]
        u2 = urllib.parse.urlunparse(p._replace(path=re.sub(r'/products?/[^/?#]+', '/products/' + c['handle'], p.path, flags=re.I), query=urllib.parse.urlencode({k: v[0] for k, v in qs.items()})))
    assert c['handle'] in u2.lower() or urllib.parse.quote(c['handle']) in u2, u2
    u0 = f"https://{c['host']}/products/{c['handle']}{q}"
    return dict(u=u2, u0=u0, dc=tpl.get('dc', ''), pa=tpl['pa'], nc=tpl.get('nc', False), bn=tpl['bn'], b=tpl.get('b', tpl['bn']), ncn=tpl.get('ncn'))


# ---------------------------------------------------------------- 0b. retired sets the brand sells again (config/fym-revived-retired.json, Dec 29)
for _rk, _v in (jload(REPO + 'config/fym-revived-retired.json', {}) or {}).get('items', {}).items():
    _o = T.get(_rk)
    if not _o or not _o.get('rt'): continue
    try:
        _pj = json.loads(get(f"https://{_v['host']}/products/{_v['handle']}.json", 60))['product']
    except Exception as _e:
        SUM['notes'].append(f"{_rk}: store not read ({str(_e)[:60]}); stays retired"); continue
    _av = any(x.get('available', True) for x in _pj.get('variants') or [])
    _o.update(link(dict(host=_v['host'], handle=_v['handle'], brand=_v['brand'])))
    _o['rt'] = False
    if _av: _o.pop('oos', None); _o.pop('so', None)
    else: _o['oos'] = 1; _o['so'] = 1
    SUM['stock'].append({'key': 't:' + _rk, 'name': _o.get('n'), 'brand': _o.get('bn'), 'change': 'Back in stock' if _av else 'Now sold out'})
    SUM['notes'].append(f"{_o.get('n')} ({_o.get('bn')}): retired set sold again, shop link restored to /products/{_v['handle']}")

# ---------------------------------------------------------------- 0c. removed partners (config/code-truth.json removed_brands, Dec 29)
# Tiffany Dec 28: Mahjong Row & Co. mats stay in the app (good masculine-neutral matches), tiles stay out, NO code claim:
# shop link = the plain product page, no discount-code page, not ranked as a partner.
_RB = (jload(REPO + 'config/code-truth.json', {}) or {}).get('removed_brands') or {}
_n = collections.Counter()
for _coll, _lab in ((M, 'mats'), (R, 'racks'), (T, 'tiles')):
    for _k, _o in _coll.items():
        if _o.get('bn') not in _RB or not (_o.get('pa') or _o.get('dc') or '/discount/' in str(_o.get('u'))): continue
        _u = str(_o.get('u0') or _o.get('u') or '')
        if '/discount/' in _u and 'redirect=' in _u:
            _p = urllib.parse.urlsplit(_u); _u = f"https://{_p.netloc}" + urllib.parse.unquote(_u.split('redirect=', 1)[1]).split('?')[0]
        if _u.startswith('http'): _u = re.sub(r'[?&]sca_ref=[^&]*', '', _u); _o['u'] = _u
        _o['pa'] = False; _o['dc'] = ''; _o['nc'] = False; _n[_lab] += 1
if _n: SUM['notes'].append('no longer partners (' + ', '.join(_RB) + '): code removed from ' + ', '.join(f'{v} {k}' for k, v in _n.items()))

# ---------------------------------------------------------------- 0d. affiliate link params (Tiffany Dec 30 9:40pm "Yes, add it")
# Every FYM link to a brand whose affiliate program tags the URL gets that tag. Mah Jongg Maven: ?sld=52.
_AFP = {'mahjonggmaven.com': ('sld', '52')}
_na = 0
for _coll in (M, R, T):
    for _o in _coll.values():
        _u = _o.get('u')
        if not isinstance(_u, str) or not _u.startswith('http'): continue
        _h = urllib.parse.urlsplit(_u).netloc.lower().removeprefix('www.')
        if _h in _AFP:
            _kq, _vq = _AFP[_h]
            if re.search(r'[?&]' + _kq + '=', _u): continue
            _o['u'] = _u + ('&' if '?' in _u else '?') + f'{_kq}={_vq}'; _na += 1
if _na: SUM['notes'].append(f'affiliate tag added to {_na} shop links (Mah Jongg Maven ?sld=52)')

# ---------------------------------------------------------------- 1. stock
STK = jload(W + '/stock.json')
if STK:
    items = {}
    for kind, coll in (('m', M), ('r', R)):
        for k, o in coll.items():
            if not o.get('hid'): items[f'{kind}:{k}'] = o
    vis = {s['tile'] for s in S}
    for k, o in T.items():
        if k in vis: items[f't:{k}'] = o
    for key, o in items.items():
        r = STK['items'].get(key)
        if not r or o.get('rt'): continue
        sure = r['how'].startswith('shopify') or r['how'].startswith('woo')
        # Dec 28: a card with twin listings (o['tw']) is in stock if ANY listing is; sold out only when every listing is read and out
        _tw = [x for _, x in (o.get('tw') or []) if x != key[2:]] if key[0] == 'm' else []
        if _tw:
            _rs = [STK['items'].get('m:' + x) for x in _tw]
            if any(x and x['in'] for x in _rs): r = dict(r, **{'in': True}); sure = sure or any(x and x['in'] and (x['how'].startswith('shopify') or x['how'].startswith('woo')) for x in _rs)
            elif not all(x and (x['how'].startswith('shopify') or x['how'].startswith('woo')) for x in _rs): sure = sure and r['in']   # a twin unread: never mark sold out on a guess
        was = bool(o.get('oos'))
        if sure and not r['in'] and not was:
            o['oos'] = 1
            if key[0] == 't': o['so'] = 1
            SUM['stock'].append({'key': key, 'name': o.get('n'), 'brand': o.get('bn'), 'change': 'Now sold out'})
        elif sure and r['in'] and (was or (key[0] == 't' and o.get('so') == 1)) and not o.get('pre'):
            o.pop('oos', None)
            if key[0] == 't': o.pop('so', None)
            SUM['stock'].append({'key': key, 'name': o.get('n'), 'brand': o.get('bn'), 'change': 'Back in stock'})
    D['stk'] = TODAY.strftime('%b ') + str(TODAY.day)
    SUM['stock_checked'] = D['stk']; SUM['stock_counts'] = dict(collections.Counter(x['change'] for x in SUM['stock']))
    SUM['stock_unread'] = sum(1 for r in STK['items'].values() if r['how'].startswith('unknown'))

# ---------------------------------------------------------------- 2. adds
CHUNK = {}; IDX = {}; MCSEED = {}; INL_N = 0
mcmax = max(int(re.search(r'm/(\d+)\.webp', m['f']).group(1)) for m in M.values() if re.match(r'm/99\d+\.webp', m['f']))
idx_cfg, _, _ = cfg_span(h); CI = len(idx_cfg['cn'])   # the new chunk's index
PFX = 'data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20data-fym=%27'


def tok(k, w, hh, solid=True):
    return PFX + k + '%27%20width=%27' + str(w) + '%27%20height=%27' + str(hh) + '%27%20viewBox=%270%200%20' + str(w) + '%20' + str(hh) + '%27%3E' + ('' if solid else '%3Crect%20width=%27' + str(w) + '%27%20height=%27' + str(hh) + '%27%20fill=%27%23f3e6dc%27/%3E') + '%3C/svg%3E'


def put(key, uri, w, hh):
    CHUNK[key] = uri; IDX[key] = [CI, w, hh, 1]


# Dec 24: Table view drawings for racks that earlier daily releases added without one (checked list; see the file's "why").
for _k, _v in jload(REPO + 'config/fym-rack-tvd-backfill.json', {}).get('racks', {}).items():
    _im, _w, _h = _v[:3]
    if _k in R and not TV.get('rk', {}).get(_k) and R[_k].get('im') == _im:
        _tk = _im
        if len(_v) > 3: _tk = 'tv' + _im; put(_tk, _v[3], _w, _h)   # a re-cut used for Table view only
        TV.setdefault('rk', {})[_k] = 1; TV.setdefault('ro', {})[_k] = tok(_tk, _w, _h); TV.setdefault('fin', {}).setdefault(_k, [R[_k].get('rf', ['wood'])[0]])
ADD = TAG
CO_MATS, CO_SETS = {}, {}
groups = collections.defaultdict(list)
SEARCH_ONLY = set(RULES.get('search_only_brands', ['Splash of Color', 'Mahjong Studios']))
STK_NEW = {}


_SNO = json.load(open(os.path.join(REPO, 'config/fym-set-name-overrides.json'))) if os.path.exists(os.path.join(REPO, 'config/fym-set-name-overrides.json')) else {}
def short_set_name(n):
    if n in _SNO: return _SNO[n]
    # store titles like 'Social Butterfly American Mahjong Tile Set – Bright Colorway · Blue Skies' -> 'Social Butterfly · Blue Skies'
    base, _, var = n.partition(' · ')
    base = re.sub(r'\s*\b(american\s+)?mah[- ]?jj?ongg?\s+(tile\s+)?set\b|\s*\btile\s+set\b', '', base, flags=re.I).strip(' -–—|')
    full = base + (' · ' + var if var else '')
    if len(full) > 48 and re.search(r'\s[–—-]\s', base): base = re.split(r'\s[–—-]\s', base)[0].strip(); full = base + (' · ' + var if var else '')
    if len(full) > 48: full = re.sub(r'\s*\bmah[- ]?jj?ongg?\s+tiles?(\s+set)?\b', '', full, flags=re.I).strip(' -–—|')
    # Dec 30: bracketed notes ('(Floral Garden Style) (Single Layer)') go first when the name is too long; then cut; then no half bracket
    while len(full) > 48 and re.search(r'\s*\([^()]*\)', full): full = re.sub(r'\s*\([^()]*\)(?!.*\()', '', full, count=1).strip()
    while len(full) > 48 and ' ' in full: full = full.rsplit(' ', 1)[0].rstrip(' -–—·,')
    if full.count('(') != full.count(')'): full = re.sub(r'\s*\([^)]*$', '', full).replace(')', '').strip(' -–—·,')
    return full


HOLRX = re.compile(r'christmas|xmas|hanukk?ah|chanukah|santa|reindeer|snow|ski\b|noel|jingle|mistletoe|nutcracker|holly|merry|winter wonderland|gingerbread|candy cane|menorah|dreidel', re.I)
new_mats, new_sets, new_racks = [], [], []
# Dec 19: two listings of the same artwork (size variants, e.g. SI Eternal Mandala 31" + 33") passed the photo check one by one and
# reached QA. A visible mat whose photo matches one already added in this run (dHash, <= 6 bits of 64) is pulled here, by machine.
def _dh(im_):
    g = np.asarray(im_.convert('L').resize((9, 8), Image.LANCZOS), dtype=np.int16); return (g[:, 1:] > g[:, :-1]).flatten()
_seen_art = []
for cid, c in CAND.items():
    if c['held']:
        SUM['held'].append({'kind': c['kind'], 'brand': c['brand'], 'name': c['name'], 'why': '; '.join(c['held']), 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
    d = DEC[cid]
    if not d.get('ok'):
        SUM['rejected'].append({'kind': c['kind'], 'brand': c['brand'], 'name': c['name'], 'why': d.get('why', 'photo check'), 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
    # Dec 23: a store whose links are per-product short links (Tala: ShopMy pins she makes) has no link form to copy; that
    # crashed 1.25.42's build. Such a product is held with a written reason until its own link exists.
    try: L = link(c)
    except (AssertionError, StopIteration) as _le:
        SUM['held'].append({'kind': c['kind'], 'brand': c['brand'], 'name': c['name'], 'why': 'no affiliate link form for this store (needs its own link): ' + str(_le)[:80], 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
    name = MW.scrub(d.get('name') or re.sub(r'\s*\((pre-?order)\)\s*|\s*-\s*pre-?order', '', c['name'], flags=re.I).strip())
    # Dec 30 (QA hold 1.25.56): a long product title plus a colourway ('Round Mahjong Mat with Fringe or Pom-Poms: Everyday Designs (36") · Dear Diary Lilac')
    # showed 30 identical cut-off card titles. A mat whose name is too long for the card is named by its colourway.
    # Jan 1 2027 (QA hold 1.25.58): that rule left 8 cards named only "Blue", "Apricot", "Modern Aqua". Tidy the design name first
    # (sizes, shipping notes, "Mahjong Mat"); keep "Design · Colour" when the tidy design is short, else the colourway as before.
    def _tidy(t):
        t = re.sub(r'\([^)]*\)', ' ', t); t = re.sub(r'\d+(\.\d+)?\s*["\u2033]\s*x\s*\d+(\.\d+)?\s*["\u2033]?', ' ', t)
        t = re.sub(r'\b(larger|large)\b(\s*size)?\s*:?|\bmahjong mat\b|\b\d\s*mm( or \d\s*mm)?\b|\bsoft/smooth\b|-\s*special price.*$', ' ', t, flags=re.I)
        return re.sub(r'\s{2,}', ' ', re.sub(r'^[\s\-\u2013\u2014:]+|[\s\-\u2013\u2014:]+$', '', t)).strip()
    if c['kind'] == 'mat' and not d.get('name') and len(name) > 40:
        _b, _, _v = name.rpartition(' · ') if ' · ' in name else (name, '', '')
        _tb = _tidy(_b)
        if _v: name = (_tb + ' · ' + _v) if 0 < len(_tb) <= 24 else _v
        elif 0 < len(_tb) < len(name): name = _tb
    if c['kind'] == 'mat' and name in _SNO: name = _SNO[name]
    key = c['key']; im = photo(c, d.get('photo', 'a'))
    if d.get('crop'): x0, y0, x1, y1 = d['crop']; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))   # e.g. ONE rack out of a group shot
    im = trim(im)
    rec = {'kind': {'mat': 'Mat', 'tiles': 'Tile set', 'rack': 'Rack'}[c['kind']], 'brand': L['bn'], 'name': name, 'key': key, 'url': L['u0'],
           'change': 'Added to the app' + (' (sold out in the shop)' if not c['avail'] else '') + (' (preorder)' if c['pre'] else ''), 'cls': d.get('cls')}
    th = im.copy(); th.thumbnail((240, 240)); rec['img'] = jpg_uri(th, 70)
    if c['kind'] == 'mat':
        assert key not in M, key
        if L['bn'] not in SEARCH_ONLY:
            # Dec 23: the 9x8 grey hash alone pulled Canto Lila (purple) as Canto Esmeralda (red) and Lucky Dumpling as Apres All Day:
            # centre-square mats share a layout. Same artwork must also match in colour (16x16 RGB mean difference < 8; true dup measured 0.0, false 22 and 43).
            _h = _dh(im); _cl = np.asarray(im.convert('RGB').resize((16, 16), Image.LANCZOS), dtype=np.float32)
            _dup = next((nm for hh, cc, nm in _seen_art if int((hh != _h).sum()) <= 6 and float(np.abs(cc - _cl).mean()) < 8), None)
            if _dup:
                SUM['rejected'].append({'kind': c['kind'], 'brand': c['brand'], 'name': c['name'], 'why': f'same artwork as {_dup} (added in this run): one listing per design', 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
            _seen_art.append((_h, _cl, name))
        big = im.copy(); big.thumbnail((900, 900), Image.LANCZOS); t150 = big.copy(); t150.thumbnail((150, 150), Image.LANCZOS)
        mcmax += 1; F = f'm/{mcmax}.webp'; FK = 'af' + key_id(key); TK = 'at' + key_id(key)
        put(FK, webp_uri(big, 80), big.width, big.height); put(TK, webp_uri(t150, 74), t150.width, t150.height)
        MCSEED[F] = tok(FK, big.width, big.height)
        path = tempfile.mktemp(suffix='.png'); big.save(path); sh = {}
        for fam, p in measure(path): fam = TO.get(fam, fam); sh[fam] = sh.get(fam, 0) + p
        fams = [x for x, p in sorted(sh.items(), key=lambda kv: -kv[1]) if p >= 8][:4] or [max(sh, key=sh.get)]
        hol = bool(d.get('hol', bool(HOLRX.search(name))))
        o = dict(n=name, bn=L['bn'], b=L['b'], u=L['u'], dc=L['dc'], pa=L['pa'], nc=L['nc'], rt=False, c=False, ml=False, f=F, th=TK, w=big.width, h=big.height,
                 ms=kmeans(big, 8, .03, (72, 72), .94), src='auto', add=ADD, u0=L['u0'], mf=fams, mt=list(range(len(fams))), sh=[round(sh.get(x, 0), 1) for x in fams], hol=hol)
        if hol: o.update(mf=[], mt=[], sh=[])            # gate [8]: holiday mats are not in the single-colour chips
        if L['bn'] in SEARCH_ONLY: o['hid'] = True        # gate [67]: search-only brands
        if not c['avail']: o['oos'] = 1; STK_NEW[f'm:{key}'] = {'in': False, 'how': 'shopify product (auto add)', 'price': c['price']}
        if c['pre']: o['pre'] = 1
        M[key] = o; D['order'].append(key); new_mats.append(len(D['order']) - 1)
        TV['cls'][key] = d.get('cls', 'A')
        if TV['cls'][key] == 'C': TV.setdefault('why', {})[key] = d.get('why') or 'no flat, top-down photo of this mat yet.'
        TV['pm'][key] = pm(c, c['price'])
        _, tone, _ = read_image(path); CO_MATS[key] = {'sw': o['ms'], 'tone': tone}; os.remove(path)
    elif c['kind'] == 'tiles':
        assert key not in T, key
        name = short_set_name(name)                        # gate [47]: card titles fit (<= 48 characters)
        sl = slug(L['bn'].split()[0] + '-' + name)
        while any(s['slug'] == sl for s in S): sl += '-2'
        full = im.copy(); full.thumbnail((1000, 1000), Image.LANCZOS); full.save(f'{OUT}/{TAG}/{sl}.jpg', quality=86)
        S_ = min(full.size); sq = full.crop(((full.width - S_) // 2, (full.height - S_) // 2, (full.width + S_) // 2, (full.height + S_) // 2)).resize((170, 170), Image.LANCZOS)
        PK = 'ap' + key_id(key); put(PK, webp_uri(sq, 60), 170, 170)
        o = dict(full=PIN + f'{TAG}/{sl}.jpg', n=name, bn=L['bn'], u=L['u'], dc=L['dc'], pa=L['pa'], nc=L['nc'], rt=False, pile=PK, cat=True, src='store photo (auto)', add=ADD, u0=L['u0'])
        if not c['avail']: o.update(oos=1, so=1); STK_NEW[f't:{key}'] = {'in': False, 'how': 'shopify product (auto add)', 'price': c['price']}
        if c['pre']: o['pre'] = 1
        T[key] = o
        tmpl = next(s for s in S if s.get('cat') and not s['m'] and not s.get('hid'))
        s = {k_: v for k_, v in tmpl.items() if k_ not in ('cr', 'fp', 'fz', 'sb', 'hid', 'tag', 'album', 'bsw')}
        faces = kmeans(full, 6, .05, (120, 100), .82)
        tc = d.get('tc') or next((x for x, _ in faces if sum(int(x[j:j + 2], 16) for j in (1, 3, 5)) < 560), faces[0][0])
        s.update(slug=sl, name=name, maker=L['bn'], tile=key, tc=tc, m=[], album='', tag='', cat=True, rank=list(tmpl['rank']), cr=[])
        S.append(s); new_sets.append(len(S) - 1)
        back = d.get('back') or '#f4efe6'; wall = {'b': back}
        if d.get('back_box'):
            bp = photo(c, d.get('back_photo', d.get('photo', 'a'))); x0, y0, x1, y1 = d['back_box']
            patch = bp.crop((int(x0 * bp.width), int(y0 * bp.height), int(x1 * bp.width), int(y1 * bp.height)))
            if patch.width > 3.6 * patch.height: cx = patch.width // 2; hw = int(1.8 * patch.height); patch = patch.crop((cx - hw, 0, cx + hw, patch.height))
            if patch.height > 3.6 * patch.width: cy = patch.height // 2; hh_ = int(1.8 * patch.width); patch = patch.crop((0, cy - hh_, patch.width, cy + hh_))
            if min(patch.size) >= 100:
                patch.thumbnail((360, 360))
            # Dec 18 2026 (Tiffany 6:27am): machine check, ONE tile back only. A crop showing several tiles is dropped (plain colour) and listed.
            sys.path.insert(0, REPO + 'scripts/checks'); import wall_patch_check as _wpc
            _why = _wpc.bad(patch) if min(patch.size) >= 100 else ''
            if _why:   # a busy ONE-tile print passes only with a by-eye record for this exact patch (config/fym-wall-patch-ok.json)
                import io as _io; _b = _io.BytesIO(); patch.save(_b, 'WEBP', quality=80); _why = '' if _wpc.passed_by_eye(sl, _b.getvalue()) else _why
            if _why: SUM['notes'].append(f"{name}: back patch refused ({_why}); plain back colour until a one-back patch is cut"); d['back_why'] = 'patch refused by wall_patch_check: ' + _why
            if min(patch.size) >= 100 and not _why:
                patch.save(f'{OUT}/{TAG}/patch-{sl}.webp', 'WEBP', quality=80); wall['p'] = PIN + f'{TAG}/patch-{sl}.webp'
        if 'p' not in wall:
            EXC = jload(REPO + 'config/fym-backs-exceptions.json'); EXC['exceptions'][sl] = {'reason': d.get('back_why') or 'no store photo shows the tile backs (auto add ' + NEWV + ')', 'by': 'FYM auto release', 'date': TODAY.isoformat()}
            jsave(REPO + 'config/fym-backs-exceptions.json', EXC)
            SUM['notes'].append(f"{name}: plain back colour in Table view (no store photo shows the backs)")
        TV['backs'][sl] = wall; TV['pt'][key] = pm(c, c['price'])
        rgb = tuple(int(back[j:j + 2], 16) for j in (1, 3, 5)); lab = rgb2lab(np.array(rgb, float).reshape(1, 1, 3) / 255).reshape(3)
        hue = (np.degrees(np.arctan2(lab[2], lab[1])) + 360) % 360; chroma = np.hypot(lab[1], lab[2])
        g = ('Ivory' if lab[0] > 80 and chroma < 18 else 'Brown' if chroma < 25 and lab[0] < 60 else 'Pink' if (hue < 20 or hue > 330) and lab[0] > 60 else
             'Red' if hue < 45 or hue > 330 else 'Yellow & Orange' if hue < 100 else 'Green' if hue < 200 else 'Blue' if hue < 285 else 'Purple')
        groups[g].append(name)
        if HOLRX.search(name) or d.get('hol'): groups['Holiday'].append(name)
        CO_SETS[sl] = {'sw': faces, 'tone': None, 'src': 'store photo (auto ' + NEWV + ')', 'back': back}
        rec['slug'] = sl
    else:   # rack: cut from a plain background
        assert key not in R, key
        a = np.asarray(im.convert('RGB')).astype(int); bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
        import scipy.ndimage as ndi
        m0 = ndi.binary_fill_holes(ndi.binary_opening(np.abs(a - bg).sum(2) > 42, iterations=1))   # pale racks: no see-through holes
        # Dec 25 (QA 1.25.44 Shell Blue sliver; Virora white halos): keep only the largest piece and shave the light fringe.
        lab_, n_ = ndi.label(m0)
        if n_ > 1: m0 = lab_ == (1 + int(np.argmax(ndi.sum(m0, lab_, range(1, n_ + 1)))))
        m0 = ndi.binary_erosion(m0, iterations=max(2, round(a.shape[1] / 360 * 1.5)))
        mask = m0.astype('uint8') * 255
        cut = im.convert('RGBA'); cut.putalpha(Image.fromarray(mask)); bb = cut.getbbox(); cut = cut.crop(bb); cut.thumbnail((360, 360))
        # Dec 24: a rack shot on the diagonal has a box only a little wider than tall and passed "height > width" (Anders Ruff Cherry
        # Lacquer, Regatta Navy). A horizontal rack is 5-10x wider than tall: require at least 2.5x.
        why_r = ('the photo is not one horizontal rack (rack cards show a horizontal rack; gate [97])' if cut.width < 2.5 * cut.height else
                 'this brand\'s racks need a checked single-rack photo first (gate [92])' if L['bn'] in ('Mahjong Register', 'Mahjong Row & Co.') else None)
        if why_r:
            SUM['rejected'].append({'kind': 'rack', 'brand': L['bn'], 'name': c['name'], 'why': why_r, 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
        b_ = io.BytesIO(); cut.save(b_, 'WEBP', quality=80); IK = 'ar' + key_id(key)
        put(IK, 'data:image/webp;base64,' + base64.b64encode(b_.getvalue()).decode(), cut.width, cut.height)
        px = np.asarray(cut).reshape(-1, 4); px = px[px[:, 3] > 200][:, :3]
        hx = '#%02x%02x%02x' % tuple(int(v) for v in np.median(px, axis=0)) if len(px) else '#cccccc'
        m_ = re.search(r'(\d{2})\s*(?:"|in\b|inch)', c['name'])
        o = dict(n=name, bn=L['bn'], b=L['b'], u=L['u'], dc=L['dc'], pa=L['pa'], nc=L['nc'], rt=False, c=False, ml=False, sk=False, hx=d.get('hx') or hx,
                 rf=[d.get('rf') or 'neutral'], im=IK, pq=int(d.get('pq', 4)), len=float(d.get('len') or (m_.group(1) if m_ else 18)), add=ADD, u0=L['u0'])
        if re.search(jload(REPO + 'config/fym-rack-pearl-nov01.json')['words'], name, re.I) and 'pearl' not in o['rf']: o['rf'].append('pearl')   # gate [141]
        if L['bn'] in SEARCH_ONLY: o['hid'] = True
        if not c['avail']: o['oos'] = 1; STK_NEW[f'r:{key}'] = {'in': False, 'how': 'shopify product (auto add)', 'price': c['price']}
        TV.setdefault('rt', {})[key] = o['rf'][0]; TV.setdefault('price', {})[key] = pm(c, c['price'])   # gate [173]: Table view + price
        # Dec 24 (QA 1.25.44): without TVD.rk + TVD.ro the app greys a new rack out in the picker ("Only a group or angled photo")
        # and never puts it on the table. The checked horizontal cut-out above IS the Table view drawing (same token form as the
        # Nov 07 Table view racks: an alpha strip, ~360 px wide).
        TV.setdefault('rk', {})[key] = 1; TV.setdefault('ro', {})[key] = tok(IK, cut.width, cut.height); TV.setdefault('fin', {})[key] = [o['rf'][0]]
        TV.get('rkw', {}).pop(key, None)
        R[key] = o; new_racks.append(key)
    if L.get('ncn'): (M if c['kind'] == 'mat' else T if c['kind'] == 'tiles' else R)[key]['ncn'] = L['ncn']
    SUM['added'].append(rec)

# Her Dec 29 3:21am fixes: flat mats + tile photos that fill the circle (builder/fym_fix_dec29/photos.py; applies once)
sys.path.insert(0, REPO + 'builder'); from fym_fix_dec29 import photos as _ph29
_ph29.apply(globals())
# Her Dec 29 8:43pm fix: sharp rack drawings for the saved match card (builder/fym_fix_dec30/sharp.py; applies once). Never blocks a release.
try:
    from fym_fix_dec30 import sharp as _sh30; _sh30.apply(globals())
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_dec30/sharp.py:', str(_e)[:300])

# Her Dec 30 9:09am ask: the four retired album sets that were never in the app (builder/fym_fix_dec30/vault4.py; applies once). Never blocks.
try:
    from fym_fix_dec30 import vault4 as _v430; _v430.apply(globals())
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_dec30/vault4.py:', str(_e)[:300])

# Her Jan 1 2027 3:30 + 3:33pm asks: Peace Love Chartreuse (not neon) + Red, Bird & Bamboo off-whites (not grey). Applies once. Never blocks.
try:
    from fym_fix_jan01 import rackcolor as _rc01; _rc01.apply(globals())
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_jan01/rackcolor.py:', str(_e)[:300])
# Her Jan 1 2027 4:31pm rule: no "Premium" on a Sunday Mahjong mat name. Runs every release (new Sunday mats too). Never blocks.
try:
    from fym_fix_jan01 import sundaynames as _sn01; _sn01.apply(globals())
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_jan01/sundaynames.py:', str(_e)[:300])
# Her Jan 1 2027 7:53pm note: MAHJMATCH does not work on Miss Mahjong's starter sets (config/code-exclusions.json). Runs every release. Never blocks.
try:
    from fym_fix_jan01 import codeexclusions as _ce01; _ce01.apply(globals())
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_jan01/codeexclusions.py:', str(_e)[:300])
try:
    from fym_fix_jan02 import names as _nm02; _nm02.apply(globals())
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_jan02/names.py:', str(_e)[:300])

# gate [100]: sweep mats this run did not add get their reason on config/partner-mat-sweep-ignore.json (pulled ones are re-checked every run)
IG = jload(REPO + 'config/partner-mat-sweep-ignore.json'); ig_ch = False
for cid, c in CAND.items():
    if c['kind'] != 'mat': continue
    k_ = re.sub(r'^(www\.|shop\.)', '', c['host']) + '/' + c['handle']
    dup = next((x for x in c['held'] if x.startswith('already in the app')), None)
    if dup: IG['items'][k_] = {'name': c['name'], 'reason': 'same product already in FYM (the store renamed or relisted it): ' + dup, 'added': TODAY.isoformat(), 'by': 'FYM auto release'}; ig_ch = True
    elif not c['held'] and not DEC.get(cid, {}).get('ok', True): IG['items'][k_] = {'name': c['name'], 'reason': 'FYM auto photo check ' + TODAY.isoformat() + ': ' + DEC[cid].get('why', 'pulled'), 'added': TODAY.isoformat(), 'by': 'FYM auto release'}; ig_ch = True
if ig_ch: jsave(REPO + 'config/partner-mat-sweep-ignore.json', IG)

# BACKG groups for the new tile sets
j = h.index('const BACKG=') + len('const BACKG='); BG, bend = dec.raw_decode(h[j:]); bend += j
for g, names in groups.items():
    if g not in BG: continue
    for n in names:
        if n not in BG[g]: BG[g].append(n)
h = h[:j] + json.dumps(BG, ensure_ascii=False) + h[bend:]
i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8; _, e2 = dec.raw_decode(h[i:]); end = i + e2
C = jload(REPO + 'config/fym-colour-oct25.json'); C['sets'].update(CO_SETS); C['mats'].update(CO_MATS)
json.dump(C, open(REPO + 'config/fym-colour-oct25.json', 'w'), indent=0, ensure_ascii=False)
for s2 in S:
    for jm in new_mats:
        if jm not in s2['rank']: s2['rank'].append(jm)
open(OUT + '/index.html', 'w', encoding='utf-8').write(dump(h, i, end, D))
P = OUT + '/index.html'
# My collection "New for my tiles" (docs/fym/MY-COLLECTION-SPEC.md 5): mats this run added are new as of today (builder/fym_collection/newmats.py)
try:
    _pg = open(P, encoding='utf-8').read()
    if 'window.COLLNEW=' in _pg:
        sys.path.insert(0, REPO + 'builder'); from fym_collection import newmats as _nm
        _nm.add_today([D['order'][j] for j in new_mats], TODAY.isoformat())
        _pg = re.sub(r'window\.COLLNEW=.*?;window\.COLLNEWS=.*?;', lambda _m: _nm.js(), _pg, count=1, flags=re.S)
        open(P, 'w', encoding='utf-8').write(_pg)
except Exception as _e: SUM['notes'].append('New for my tiles list not updated: ' + str(_e)[:200])
# HER FIXES THAT RIDE THE NEXT RELEASE (each is her own words, tested by Main, idempotent; listed in RUNBOOK.md "Her fixes").
# A fix that cannot apply never blocks the products: it prints one loud line and the release goes on without it.
import subprocess as _sp
for _fx in ('builder/fym_fix_dec18/tilerack12526.py', 'builder/fym_fix_dec18/badpatches12526.py', 'builder/fym_fix_dec18/plumage_photo12526.py', 'builder/fym_fix_dec29/rackrule.py', 'builder/fym_fix_dec29b/tonal.py'):
    _r = _sp.run([sys.executable, os.path.join(REPO, _fx), P], capture_output=True, text=True)
    print(('HER FIX ' + _fx + ': ' + (_r.stdout.strip() or 'ok')) if _r.returncode == 0 else ('HER FIX NOT APPLIED (tell Main): ' + _fx + ': ' + (_r.stderr.strip()[-300:] or _r.stdout.strip()[-300:])))

# Her Jan 1 2027 10:26pm fix: the tour is locked, one thing at a time (builder/fym_fix_jan02/tour.js). Never blocks a release.
try:
    sys.path.insert(0, REPO + 'builder'); from fym_fix_jan02 import tour as _tr02
    _pg = open(P, encoding='utf-8').read(); _pg = _tr02.apply(_pg); open(P, 'w', encoding='utf-8').write(_pg); print('HER FIX tour locked')
except Exception as _e: print('HER FIX NOT APPLIED (tell Main): builder/fym_fix_jan02/tour.py:', str(_e)[:300])
# Shoppers read one plain line, never our photo notes (Jan 2 2027 customer walk)
try:
    from fym_fix_jan02 import notes as _nt02
    _pg = open(P, encoding='utf-8').read(); _pg = _nt02.apply(_pg); open(P, 'w', encoding='utf-8').write(_pg); print('FIX plain photo notes')
except Exception as _e: print('FIX NOT APPLIED (tell Main): builder/fym_fix_jan02/notes.py:', str(_e)[:300])


# ---------------------------------------------------------------- 3. rankings (same rankers as every hand-made release)
def tmpdir():
    t = tempfile.mkdtemp()
    for f in os.listdir(OUT):
        if f not in ('index.html', 'c'): os.symlink(os.path.join(OUT, f), os.path.join(t, f))
    os.symlink(OUT, os.path.join(t, PIN.rstrip('/'))); shutil.copy(P, t + '/index.html'); return t


def run(script, t, *a, src=None):
    r = subprocess.run([sys.executable, script if src else REPO + script, t] + list(a), capture_output=True, text=True)
    print('  ', os.path.basename(script), '->', (r.stdout.strip().splitlines() or [''])[-1][:160])
    if r.returncode: print(r.stderr[-2500:]); sys.exit('REFUSE: ranker failed: ' + script)


if new_sets:
    t = tmpdir(); run('builder/fym_fix_oct25/v85_colorrank.py', t)
    _, _, _, D2 = load(t + '/index.html'); shutil.rmtree(t)
    crs = {s2['slug']: s2['cr'] for s2 in D2['sets'] if s2['slug'] in CO_SETS}
    h, i, end, D = load(P)
    for s2 in D['sets']:
        if s2['slug'] in crs: s2['cr'] = crs[s2['slug']]
    open(P, 'w').write(dump(h, i, end, D))
t = tmpdir()
if new_mats:
    src = open(REPO + 'builder/fym_fix_oct30/v104rank.py').read()
    a = "STUCK = {OI[k] for k, m in M.items() if not m.get('hid') and seen[k] and tail[k] <= TAIL}"; assert src.count(a) == 1
    src = src.replace(a, "STUCK = {OI[k] for k, m in M.items() if not m.get('hid') and m.get('add') == '" + ADD + "'}")
    b = 'STUCK |= _blk'; assert src.count(b) == 1; src = src.replace(b, '_blk = set()')
    _R = "REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))"; assert src.count(_R) == 1
    open(t + '/_v104.py', 'w').write(src.replace(_R, 'REPO = ' + repr(REPO.rstrip('/'))))
    run(t + '/_v104.py', t, src=True)
run('builder/fym_fix_nov07/tilerank_v118.py', t)
h, i, end, D = load(t + '/index.html'); shutil.rmtree(t)
for s2 in D['sets']:
    for jm in new_mats: assert jm in s2['rank'], ('new mat missing from a set rank', s2['slug'])
BGH = set(json.loads(re.search(r'BACKG=(\{.*?\});', h).group(1)).get('Holiday', [])); O_ = D['order']; MM = D['mats']
for s2 in D['sets']:
    if s2.get('hid') or s2['name'] not in BGH or not s2.get('cr'): continue
    pk = {e[0] if isinstance(e, list) else e for e in (s2.get('m') or [])}
    vis = [j for j in s2['cr'] if not MM[O_[j]].get('hid')]
    if not any(MM[O_[j]].get('pa') and MM[O_[j]].get('hol') for j in vis[:30]): continue
    am = [j for j in vis[:60] if MM[O_[j]].get('b') == 'Amazon' and O_[j] not in pk]
    if not am: continue
    rest = [j for j in s2['cr'] if j not in am]; n6 = 0; at = len(rest)
    for x, j in enumerate(rest):
        if not MM[O_[j]].get('hid') and O_[j] not in pk:
            n6 += 1
            if n6 == 6: at = x + 1; break
    s2['cr'] = rest[:at] + am + rest[at:]
CM = jload(REPO + 'config/fym-colour-oct25.json')['mats']
def yellow(k):
    for hx, w in (CM.get(k) or {}).get('sw', []):
        L_ = rgb2lab(np.array([[[int(hx[q:q + 2], 16) / 255 for q in (1, 3, 5)]]]))[0, 0]
        if w >= .12 and L_[2] >= 30 and L_[0] >= 60 and abs(L_[1]) < 25: return True
    return False
for s2 in D['sets']:
    if s2['slug'] != 'yellow-mountain-imports-aloha' or s2.get('hid') or s2['m'] or not s2.get('cr'): continue
    ok_ = [j for j in s2['cr'] if O_[j] in MM and not MM[O_[j]].get('hid') and not MM[O_[j]].get('rt')]
    if not any(yellow(O_[j]) for j in ok_[:5]):
        y = next((j for j in ok_ if yellow(O_[j])), None)
        if y is not None: s2['cr'].remove(y); s2['cr'].insert(s2['cr'].index(ok_[3]) + 1 if ok_[3] != y else 0, y)
RK = {'rank': [s2.pop('rank') for s2 in D['sets']], 'cr': [s2.pop('cr') for s2 in D['sets']]}
json.dump(RK, open(OUT + '/c/rk.json', 'w'), separators=(',', ':'))
# Dec 30 (gate [180] on 1.25.56, Virora Charmille): a new set's tile width comes from config/fym-rack-fit-nov01.json like the old ones
_RF = json.load(open(REPO + 'config/fym-rack-fit-nov01.json'))['sets']
for _s in D['sets']:
    _x = _RF.get(_s['slug']); _t = D['tiles'].get(_s['tile'])
    if _x and _x.get('tw') and _t is not None and _t.get('tw') is None: _t['tw'] = _x['tw']; SUM['notes'].append(f"{_s['slug']}: tile width {_x['tw']} in from the product page")
# Dec 31 (QA held 1.25.56 three times and 1.25.57 once for this): two NEW cards of one kind must not show the same title
# (or the same first 30 characters, what a 390 px card shows) within a brand. Stops the build; rename in decisions.json
# ("name") or pull the duplicate listing. Audit 1.25.56 'STILL OPEN' line.
_seen = collections.defaultdict(list)
for _x in D['sets']:
    if (T.get(_x.get('tile')) or {}).get('add') == ADD and not _x.get('hid'): _seen[('tiles', _x.get('maker'), _x['name'].lower()[:30])].append(_x['name'])
for _k, _o in M.items():
    # Jan 1 2027 (QA 1.25.58 round 3): the swipe card shows ~17 characters of a mat title at 390 px (147 px, 16px Bitter bold), not 30
    if _o.get('add') == ADD and not _o.get('hid'): _seen[('mat', _o.get('bn'), str(_o.get('n', '')).lower()[:17])].append(_o.get('n'))
_dup = {k: v for k, v in _seen.items() if len(v) > 1}
if _dup:
    sys.exit('BUILD STOP: new cards that read the same at phone width: ' + '; '.join(f"{k[1]} {k[0]}: {' | '.join(v)}" for k, v in _dup.items()))
# Dec 31: rack badges come off only by config/fym-badges.json 'remove' (her yes).
for _bk in (jload(REPO + 'config/fym-badges.json', {}) or {}).get('remove', []):
    if _bk in (D.get('badges') or {}): D['badges'].pop(_bk); SUM['notes'].append(f'badge removed: {_bk}')
h = dump(h, i, end, D)
# Dec 27: photos that old one-off releases wrote straight into the page (<script>/*addsNNNNN*/window.IMG["k"]="data:..."</script>,
# 1.25.18 and 1.25.21: 61 KB) move into this release's photo chunk, like every other photo, so index.html stays under its 1.5 MB
# budget (gate [179]). The app's IMG lookup is the same for both (store or chunk index). A key nothing else in the page uses is dropped.
for _m in list(re.finditer(r'<script>/\*adds\d+\*/((?:window\.IMG\["[^"]+"\]="data:image/[^"]+";?)+)</script>', h)):
    _blk = _m.group(0); _rest = h.replace(_blk, '', 1); _moved = 0
    for _k, _u in re.findall(r'window\.IMG\["([^"]+)"\]="(data:image/[^"]+)"', _m.group(1)):
        if _k in IDX or _k in idx_cfg.get('idx', {}): continue
        if _k not in _rest: SUM['notes'].append(f'inline photo {_k} dropped: nothing in the page uses it'); continue
        _w, _h = Image.open(io.BytesIO(base64.b64decode(_u.split(',', 1)[1]))).size; put(_k, _u, _w, _h); IDX[_k][3] = 0; _moved += 1   # 0: the same loading placeholder as every other chunk photo
    if all(_k in IDX or _k not in _rest for _k in re.findall(r'window\.IMG\["([^"]+)"\]=', _m.group(1))):
        h = _rest; SUM['notes'].append(f'{re.match(r"<script>/\*(adds\d+)", _blk).group(1)}: {_moved} inline photos moved into the photo chunk')

# Dec 29: full mat photos that an old release wrote inline into the page (MC["m/..."]="data:image/webp;base64,...") move into this
# release's photo chunk as well, so index.html stays under its 1.5 MB budget (gate [179]).
def _mc_move(m_):
    k_ = 'mc' + hashlib.md5(m_.group(1).encode()).hexdigest()[:10]; u_ = m_.group(2)
    w_, hh_ = Image.open(io.BytesIO(base64.b64decode(u_.split(',', 1)[1]))).size; put(k_, u_, w_, hh_)
    SUM['notes'].append(f'inline full photo {m_.group(1)} moved into the photo chunk')
    return 'MC["' + m_.group(1) + '"]=' + json.dumps(tok(k_, w_, hh_)) + ';'
h = re.sub(r'MC\["(m/\d+\.webp)"\]="(data:image/webp;base64,[^"]+)";', _mc_move, h)

# ---------------------------------------------------------------- 4. page: new photo chunk, MC seeds, loader, rankings base, version
cfg, ci, ce = cfg_span(h)
if CHUNK:
    # ~300 KB chunks like the 1.25.16 ones: jsDelivr refuses big files (its per-file limit), and the app only fetches the chunk it needs
    parts, cur, size = [], {}, 0
    for k_, v_ in CHUNK.items():
        if cur and size + len(v_) > 300_000: parts.append(cur); cur, size = {}, 0
        cur[k_] = v_; size += len(v_)
    if cur: parts.append(cur)
    for n_, part in enumerate(parts):
        nm_ = CHN.replace('.json', f'-{n_:02d}.json'); ci_ = len(cfg['cn'])
        json.dump(part, open(OUT + '/c/' + nm_, 'w'), separators=(',', ':'))
        cfg['cn'].append([[PIN + 'c/', RAW + 'c/'], nm_])
        for k_ in part: IDX[k_][0] = ci_
    cfg['idx'].update(IDX)
cfg['rkb'] = [PIN + 'c/', RAW + 'c/']
h = h[:ci] + json.dumps(cfg, separators=(',', ':'), ensure_ascii=False) + h[ce:]
# loader: a chunk entry may be [bases, file] (photos added after 1.25.16 live in their own release folder); plain names unchanged
a = 'function getJSON(rel,b,n,BS){b=b||0;n=n||0;BS=BS||CFG.bases;var u=BS[b]+rel;'
if a in h:
    h = h.replace(a, 'function getJSON(rel,b,n,BS){if(Array.isArray(rel)){BS=rel[0];rel=rel[1];}b=b||0;n=n||0;BS=BS||CFG.bases;var u=BS[b]+rel;', 1)
assert 'if(Array.isArray(rel)){BS=rel[0];rel=rel[1];}' in h, 'loader patch missing'
seed = 'MC["m/990001.webp"]='; assert h.count(seed) == 1
h = h.replace(seed, ''.join('MC[' + json.dumps(f) + ']=' + json.dumps(v) + ';' for f, v in MCSEED.items()) + seed, 1)
assert h.count('Find Your Mat-ch ' + OLDV) >= 1
h = h.replace('Find Your Mat-ch ' + OLDV, 'Find Your Mat-ch ' + NEWV)
# Dec 31 (1.25.57 gate [105]): a new partner's logo goes on the tiles door the release its first tile set arrives, from the
# partner card logo set (config/partner-card-logos.json, pulled from each brand's own site header).
def _blogo_add(h):
    m = re.search(r'const BLOGO=(\{.*?\});const BLORD=(\[.*?\]);', h)
    if not m: return h
    bl, bo = json.loads(m.group(1)), json.loads(m.group(2))
    logos = (jload(REPO + 'config/partner-card-logos.json', {}) or {}).get('logos') or {}
    makers = {x['maker'] for x in D['sets'] if not x.get('hid')}
    pas = {o.get('bn') for X in (M, R, T) for o in X.values() if o.get('pa') and not o.get('hid')}
    add = []
    for b in sorted((makers & pas) - set(bl)):
        f = logos.get(b); f = (f.get('file') if isinstance(f, dict) else f) or ''
        fp = next((c for c in (REPO + 'assets/brand/partner-logos/card/' + f, REPO + f) if f and os.path.exists(c)), '')
        if not fp: continue
        im = Image.open(fp).convert('RGBA'); bb = im.getchannel('A').getbbox()
        if bb: im = im.crop(bb)
        im.thumbnail((360, 110)); buf = io.BytesIO(); im.save(buf, 'WEBP', quality=88)
        bl[b] = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(); bo.append(b); add.append(b)
    if add:
        SUM['notes'].append('brand logo added to the tiles door: ' + ', '.join(add))
        h = h[:m.start()] + 'const BLOGO=' + json.dumps(bl, ensure_ascii=False) + ';const BLORD=' + json.dumps(bo, ensure_ascii=False) + ';' + h[m.end():]
    return h
h = _blogo_add(h)
# Dec 31 (her 1:16pm ask via Main 1:35pm): count PEOPLE as well as visits, and never count our own loads.
# The sheet keeps one 12-character id per event (Apps Script slices to 12), so the id carries both without a redeploy:
# 6 chars visit (new each page load) + 'p' + 5 chars person (kept in localStorage mm_vid; no name/email/IP).
# summary!D = people per day = unique last 5 chars of 12-char ids with 'p' at position 7.
# ?notrack=1 (or localStorage mm_notrack=1, set by it; ?notrack=0 clears) = send nothing.
_TOLD = "const TRK={q:[],sid:Math.random().toString(36).slice(2,10)};"
_TNEW = ("const TRK=(function(){var r=function(n){var s='';while(s.length<n)s+=Math.random().toString(36).slice(2);return s.slice(0,n);},v='',off=false;"
         "try{var qs=location.search||'';try{if(window.parent!==window)qs+='&'+parent.location.search.slice(1);}catch(e){}var qp=new URLSearchParams(qs).get('notrack');if(qp==='1')localStorage.setItem('mm_notrack','1');if(qp==='0')localStorage.removeItem('mm_notrack');"
         "off=localStorage.getItem('mm_notrack')==='1';v=localStorage.getItem('mm_vid')||'';if(!/^[a-z0-9]{5}$/.test(v)){v=r(5);localStorage.setItem('mm_vid',v);}}catch(e){v=v||r(5);}"
         "return {q:[],sid:r(6)+'p'+v,off:off};})();")
if _TOLD in h:
    h = h.replace(_TOLD, _TNEW, 1)
    h = h.replace("function trk(t,o){if(!TRK_URL)return;", "function trk(t,o){if(!TRK_URL||TRK.off)return;", 1)
    h = h.replace("function trkFlush(){if(!TRK_URL||!TRK.q.length)return;", "function trkFlush(){if(!TRK_URL||TRK.off||!TRK.q.length)return;", 1)
    SUM['notes'].append('visit counter: now counts people as well as visits; ?notrack=1 turns counting off on a device')
assert 'TRK.off' in h and "+'p'+v" in h, 'visit counter patch missing'
open(P, 'w', encoding='utf-8').write(h)
# FYM split step 1 (Dec 18): rankings by tile set: c/rk/s<i>.json + mat-door c/rk/m<b>.json; the app no longer fetches the whole rk.json
sys.path.insert(0, REPO + 'builder'); import fym_rksplit; fym_rksplit.split(OUT)
# FYM split step 2 (Dec 19): catalog by brand + search index: c/d/ files; index.html keeps what the start screen reads (builder/fym_dsplit.py)
import fym_dsplit; fym_dsplit.split(OUT)
# Dec 21 (1.25.39 gate): an earlier release's placeholder (V12538PIN/...) carried forward from its local, unpinned copy into this
# build's c/d/ data. Resolve every placeholder that is not this release's to that release's published assets commit
# (docs/FYM-VERSIONS.md 'assets @<sha>'); stop if one cannot be resolved, so nothing ships pointing at a placeholder.
def _old_pins():
    import subprocess as _sp
    V = open(REPO + 'docs/FYM-VERSIONS.md', encoding='utf-8').read(); out = {}
    for row in V.splitlines():
        m = re.match(r'\|\s*(\d+)\.(\d+)\.(\d+)\s*\|.*?assets @([0-9a-f]{7,40})', row)
        if not m: continue
        n = ''.join(m.group(1, 2, 3)); fold = f'fym-v{m.group(1)}{m.group(2)}-{m.group(3)}'
        r = _sp.run(['git', '-C', REPO, 'rev-parse', m.group(4)], capture_output=True, text=True)
        if r.returncode == 0: out[n] = (r.stdout.strip(), fold)
    return out
_op = None
for root_, _, fs_ in os.walk(OUT):
    for f_ in fs_:
        if not f_.endswith(('.json', '.js', '.html')): continue
        fp_ = os.path.join(root_, f_)
        if os.path.islink(fp_): continue
        t_ = open(fp_, encoding='utf-8', errors='ignore').read()
        olds = {m.group(1) for m in re.finditer(r'V(\d+)(?:PIN|RAW)/', t_)} - {NUM}
        if not olds: continue
        if _op is None: _op = _old_pins()
        for n in olds:
            if n not in _op: sys.exit(f'BUILD STOPPED: {os.path.relpath(fp_, OUT)} carries placeholder V{n}PIN/ and no published assets commit for it is in docs/FYM-VERSIONS.md')
            A_, fold_ = _op[n]
            t_ = t_.replace(f'V{n}PIN/', f'{JSD}{A_}/site-app/{fold_}/').replace(f'V{n}RAW/', f'{RAWB}{A_}/site-app/{fold_}/')
        open(fp_, 'w', encoding='utf-8').write(t_); print('old placeholders pinned in', os.path.relpath(fp_, OUT), sorted(olds))

# ---------------------------------------------------------------- 5. repo records
FL = jload(REPO + 'builder/fym_flags/mat_photo_flags.json'); TF = jload(REPO + 'builder/fym_flags/tile_photo_flags.json')
BC = jload(REPO + 'config/tableview-back-colors.json')
for r_ in SUM['added']:
    if r_['kind'] == 'Mat': FL[r_['key']] = {'name': r_['name'], 'brand': r_['brand'], 'flag': 'ok', 'note': f"auto release {NEWV}: store photo passed the photo check ({DEC[key_id(r_['key'])].get('photo', 'a')})"}
    if r_['kind'] == 'Tile set':
        TF[r_['slug']] = {'name': r_['name'], 'maker': r_['brand'], 'flag': 'ok', 'note': f'auto release {NEWV}: store photo', 'photo': PIN + f"{TAG}/{r_['slug']}.jpg"}
        BC[r_['slug']] = {'back': TV['backs'][r_['slug']]['b'], 'src': f'auto release {NEWV}: back colour read from the store photo by the photo check'}
jsave(REPO + 'builder/fym_flags/mat_photo_flags.json', FL); jsave(REPO + 'builder/fym_flags/tile_photo_flags.json', TF); jsave(REPO + 'config/tableview-back-colors.json', BC)
if STK or STK_NEW:
    ST_ = jload(REPO + 'config/fym-stock.json'); ST_['checked'] = TODAY.isoformat(); ST_['items'].update((STK or {}).get('items', {})); ST_['items'].update(STK_NEW)
    ST_['_about'] = 'FYM stock check (In stock only filter). Written by scripts/fym/auto (store read from the cloud, ' + TODAY.isoformat() + ').'
    json.dump(ST_, open(REPO + 'config/fym-stock.json', 'w'), indent=0, ensure_ascii=False)
SUM['counts'] = dict(collections.Counter(r_['kind'] for r_ in SUM['added']))
jsave(W + '/summary.json', SUM)
# Dec 18: products held by the big-brand cap or pulled by the photo check must come back next run. prep only scans store products
# from the last 3 days, so without this list they dropped out for good (337 Mahjong by SI mats, Puppy Love tiles). prep re-reads
# every row here whatever its date; a row leaves once the product is in the app (prep skips products already in the app).
CARRY = REPO + 'config/fym-auto-carry.json'
carry = jload(CARRY, {}) or {}
DUPES = REPO + 'config/fym-auto-dupes.json'; dupes = jload(DUPES, {}) or {}
for grp in ('held', 'rejected'):
    for h in SUM[grp]:
        if grp == 'held' and 'big-brand limit' not in h['why'] and 'Table view drawing' not in h['why']: continue
        m = re.match(r'https?://(?:www\.)?([^/]+)/products/([^/?#]+)', h['url'])
        if not m: continue
        k_ = f"{m.group(1)}/{m.group(2).lower()}"
        if grp == 'rejected' and re.search(r'same artwork|same design|already in the app|version of|pushers? (?:sold )?without racks|accessory, not a|not a tile set|20-inch mini|mini mat', h['why'], re.I):   # Dec 24: things that never become a product either
            dupes[k_] = h['why'][:160]; carry.pop(k_, None); continue   # a duplicate never comes back (Dec 18)
        carry[k_] = {'why': h['why'][:120], 'since': SUM.get('date') or NEWV}
for a in SUM['added']:
    carry.pop(re.sub(r'^www\.', '', a['key']).lower(), None)
jsave(CARRY, carry); jsave(DUPES, dupes)
s_ = state(); s_.update(built=NEWV, folder=FOLD, tag=TAG, pin=PIN, raw=RAW, built_at=now().isoformat(timespec='seconds')); save_state(s_)
print(f"BUILT {NEWV} ({FOLD}): added {SUM['counts']}, rejected {len(SUM['rejected'])}, held {len(SUM['held'])}, stock {SUM.get('stock_counts')}, new photos {len(CHUNK)}")
