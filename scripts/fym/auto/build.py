#!/usr/bin/env python3
"""FYM auto release, step 2 of 4: BUILD (scripts/fym/auto/RUNBOOK.md).
Reads $FYM_AUTO_WORK/{build/index.html, build/c/rk.json, stock.json, candidates.json, decisions.json} and writes the next release folder
$FYM_AUTO_WORK/out/<fym-vXYY-Z>/ (index.html with V<n>PIN/ placeholders, c/rk.json, c/a000.json new photos, <tag>/ tile photos + wall patches)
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
CAND = {c['id']: c for c in jload(W + '/candidates.json')['candidates']}
DEC = jload(W + '/decisions.json', {})
missing = [i for i, c in CAND.items() if not c['held'] and i not in DEC]
if missing: sys.exit(f'REFUSE: {len(missing)} candidates have no photo-check decision (decisions.json): ' + ', '.join(missing[:8]))
h, i, end, D = load(B0 + '/index.html'); OLDV = version(h); NEWV = bump(OLDV); FOLD = folder(NEWV); TAG = tag(NEWV)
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
    n = 'abcde'.index(letter); p = f"{W}/img/{c['id']}/{n}.jpg"; assert os.path.exists(p), (c['id'], letter); return Image.open(p).convert('RGB')


def pm(c, price):
    pct = PCT.get(c['brand']) or 0
    return [round(price, 2), round(price * (1 - pct / 100), 2), 1 if pct else 0]


def link(c):
    """the store's own affiliate link form, taken from an existing product of the same store"""
    tpl = next(o for coll in (M, T, R) for o in coll.values() if not o.get('hid') and not o.get('rt') and (o.get('pa') or o.get('bn') == c['brand']) and handle_of(o.get('u0') or o.get('u')) and nohost(handle_of(o.get('u0') or o.get('u'))[0]) == nohost(c['host']) and o.get('u'))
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


ADD = TAG
CO_MATS, CO_SETS = {}, {}
groups = collections.defaultdict(list)
HOLRX = re.compile(r'christmas|xmas|hanukk?ah|chanukah|santa|reindeer|snow|ski\b|noel|jingle|mistletoe|nutcracker|holly|merry|winter wonderland|gingerbread|candy cane|menorah|dreidel', re.I)
new_mats, new_sets, new_racks = [], [], []
for cid, c in CAND.items():
    if c['held']:
        SUM['held'].append({'kind': c['kind'], 'brand': c['brand'], 'name': c['name'], 'why': '; '.join(c['held']), 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
    d = DEC[cid]
    if not d.get('ok'):
        SUM['rejected'].append({'kind': c['kind'], 'brand': c['brand'], 'name': c['name'], 'why': d.get('why', 'photo check'), 'url': f"https://{c['host']}/products/{c['handle']}"}); continue
    L = link(c); name = MW.scrub(d.get('name') or re.sub(r'\s*\((pre-?order)\)\s*|\s*-\s*pre-?order', '', c['name'], flags=re.I).strip())
    key = c['key']; im = trim(photo(c, d.get('photo', 'a')))
    rec = {'kind': {'mat': 'Mat', 'tiles': 'Tile set', 'rack': 'Rack'}[c['kind']], 'brand': L['bn'], 'name': name, 'key': key, 'url': L['u0'],
           'change': 'Added to the app' + (' (sold out in the shop)' if not c['avail'] else '') + (' (preorder)' if c['pre'] else ''), 'cls': d.get('cls')}
    th = im.copy(); th.thumbnail((240, 240)); rec['img'] = jpg_uri(th, 70)
    if c['kind'] == 'mat':
        assert key not in M, key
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
        if not c['avail']: o['oos'] = 1
        if c['pre']: o['pre'] = 1
        M[key] = o; D['order'].append(key); new_mats.append(len(D['order']) - 1)
        TV['cls'][key] = d.get('cls', 'A')
        if TV['cls'][key] == 'C': TV.setdefault('why', {})[key] = d.get('why') or 'no flat, top-down photo of this mat yet.'
        TV['pm'][key] = pm(c, c['price'])
        _, tone, _ = read_image(path); CO_MATS[key] = {'sw': o['ms'], 'tone': tone}; os.remove(path)
    elif c['kind'] == 'tiles':
        assert key not in T, key
        sl = slug(L['bn'].split()[0] + '-' + name)
        while any(s['slug'] == sl for s in S): sl += '-2'
        full = im.copy(); full.thumbnail((1000, 1000), Image.LANCZOS); full.save(f'{OUT}/{TAG}/{sl}.jpg', quality=86)
        S_ = min(full.size); sq = full.crop(((full.width - S_) // 2, (full.height - S_) // 2, (full.width + S_) // 2, (full.height + S_) // 2)).resize((170, 170), Image.LANCZOS)
        PK = 'ap' + key_id(key); put(PK, webp_uri(sq, 60), 170, 170)
        o = dict(full=PIN + f'{TAG}/{sl}.jpg', n=name, bn=L['bn'], u=L['u'], dc=L['dc'], pa=L['pa'], nc=L['nc'], rt=False, pile=PK, cat=True, src='store photo (auto)', add=ADD, u0=L['u0'])
        if not c['avail']: o.update(oos=1, so=1)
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
            if min(patch.size) >= 100:
                patch.thumbnail((360, 360)); patch.save(f'{OUT}/{TAG}/patch-{sl}.webp', 'WEBP', quality=80); wall['p'] = PIN + f'{TAG}/patch-{sl}.webp'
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
        mask = (np.abs(a - bg).sum(2) > 42).astype('uint8') * 255
        cut = im.convert('RGBA'); cut.putalpha(Image.fromarray(mask)); bb = cut.getbbox(); cut = cut.crop(bb); cut.thumbnail((360, 360))
        b_ = io.BytesIO(); cut.save(b_, 'WEBP', quality=80); IK = 'ar' + key_id(key)
        put(IK, 'data:image/webp;base64,' + base64.b64encode(b_.getvalue()).decode(), cut.width, cut.height)
        px = np.asarray(cut).reshape(-1, 4); px = px[px[:, 3] > 200][:, :3]
        hx = '#%02x%02x%02x' % tuple(int(v) for v in np.median(px, axis=0)) if len(px) else '#cccccc'
        m_ = re.search(r'(\d{2})\s*(?:"|in\b|inch)', c['name'])
        o = dict(n=name, bn=L['bn'], b=L['b'], u=L['u'], dc=L['dc'], pa=L['pa'], nc=L['nc'], rt=False, c=False, ml=False, sk=False, hx=d.get('hx') or hx,
                 rf=[d.get('rf') or 'neutral'], im=IK, pq=int(d.get('pq', 4)), len=float(d.get('len') or (m_.group(1) if m_ else 18)), add=ADD, u0=L['u0'])
        if not c['avail']: o['oos'] = 1
        R[key] = o; new_racks.append(key)
    if L.get('ncn'): (M if c['kind'] == 'mat' else T if c['kind'] == 'tiles' else R)[key]['ncn'] = L['ncn']
    SUM['added'].append(rec)

# BACKG groups for the new tile sets
j = h.index('const BACKG=') + len('const BACKG='); BG, bend = dec.raw_decode(h[j:]); bend += j
for g, names in groups.items():
    if g not in BG: continue
    for n in names:
        if n not in BG[g]: BG[g].append(n)
h = h[:j] + json.dumps(BG, ensure_ascii=False) + h[bend:]
i = h.index('const D=') + 8; _, e2 = dec.raw_decode(h[i:]); end = i + e2
C = jload(REPO + 'config/fym-colour-oct25.json'); C['sets'].update(CO_SETS); C['mats'].update(CO_MATS)
json.dump(C, open(REPO + 'config/fym-colour-oct25.json', 'w'), indent=0, ensure_ascii=False)
for s2 in S:
    for jm in new_mats:
        if jm not in s2['rank']: s2['rank'].append(jm)
open(OUT + '/index.html', 'w', encoding='utf-8').write(dump(h, i, end, D))
P = OUT + '/index.html'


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
RK = {'rank': [s2.pop('rank') for s2 in D['sets']], 'cr': [s2.pop('cr') for s2 in D['sets']]}
json.dump(RK, open(OUT + '/c/rk.json', 'w'), separators=(',', ':'))
h = dump(h, i, end, D)

# ---------------------------------------------------------------- 4. page: new photo chunk, MC seeds, loader, rankings base, version
cfg, ci, ce = cfg_span(h)
if CHUNK:
    json.dump(CHUNK, open(OUT + '/c/a000.json', 'w'), separators=(',', ':'))
    cfg['cn'].append([[PIN + 'c/', RAW + 'c/'], 'a000.json']); cfg['idx'].update(IDX)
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
open(P, 'w', encoding='utf-8').write(h)

# ---------------------------------------------------------------- 5. repo records
FL = jload(REPO + 'builder/fym_flags/mat_photo_flags.json'); TF = jload(REPO + 'builder/fym_flags/tile_photo_flags.json')
BC = jload(REPO + 'config/tableview-back-colors.json')
for r_ in SUM['added']:
    if r_['kind'] == 'Mat': FL[r_['key']] = {'name': r_['name'], 'brand': r_['brand'], 'flag': 'ok', 'note': f"auto release {NEWV}: store photo passed the photo check ({DEC[key_id(r_['key'])].get('photo', 'a')})"}
    if r_['kind'] == 'Tile set':
        TF[r_['slug']] = {'name': r_['name'], 'maker': r_['brand'], 'flag': 'ok', 'note': f'auto release {NEWV}: store photo', 'photo': PIN + f"{TAG}/{r_['slug']}.jpg"}
        BC[r_['slug']] = {'back': TV['backs'][r_['slug']]['b'], 'src': f'auto release {NEWV}: back colour read from the store photo by the photo check'}
jsave(REPO + 'builder/fym_flags/mat_photo_flags.json', FL); jsave(REPO + 'builder/fym_flags/tile_photo_flags.json', TF); jsave(REPO + 'config/tableview-back-colors.json', BC)
if STK:
    ST_ = jload(REPO + 'config/fym-stock.json'); ST_['checked'] = TODAY.isoformat(); ST_['items'].update(STK['items'])
    ST_['_about'] = 'FYM stock check (In stock only filter). Written by scripts/fym/auto (store read from the cloud, ' + TODAY.isoformat() + ').'
    json.dump(ST_, open(REPO + 'config/fym-stock.json', 'w'), indent=0, ensure_ascii=False)
SUM['counts'] = dict(collections.Counter(r_['kind'] for r_ in SUM['added']))
jsave(W + '/summary.json', SUM)
s_ = state(); s_.update(built=NEWV, folder=FOLD, tag=TAG, pin=PIN, raw=RAW, built_at=now().isoformat(timespec='seconds')); save_state(s_)
print(f"BUILT {NEWV} ({FOLD}): added {SUM['counts']}, rejected {len(SUM['rejected'])}, held {len(SUM['held'])}, stock {SUM.get('stock_counts')}, new photos {len(CHUNK)}")
