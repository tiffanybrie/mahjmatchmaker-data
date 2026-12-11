"""FYM 1.25.21 (Dec 11 2026): Mah Jongg Maven tile sets (WooCommerce store, code MAHJMATCH 5%), catalog sets (m=[]), on top of live 1.25.20.
Spec config/fym-adds-dec11-v12521.json (rules: config/curated-brands.json 'Mah Jongg Maven' tile_rules; held photos: config/maven-photo-cleanup.json).
Pattern: builder/fym_fix_dec10/adds12518.py (fast-load build: photos are files t12521/*.jpg in this release folder addressed through the
V12521PIN/ placeholder; pile thumbs are inline IMG keys; rankings live in c/rk.json of THIS release, read through CFG.rkb) with the mat part
removed (no new mats) and the Maven logo on the opening screen (logo12521.py, gate [105]).
Usage: python3 adds12521.py <build_dir>   (build_dir holds index.html = copy of 1.25.20 and c/rk.json = the rk.json CFG.rkb of 1.25.20 points at)"""
import sys, os, io, json, base64, hashlib, re, tempfile, shutil, subprocess
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
from skimage.color import rgb2lab, lab2rgb
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
sys.path.insert(0, REPO + 'scripts/checks')
import material_words as MW
B = os.path.abspath(sys.argv[1]); P = B + '/index.html'
SPEC = json.load(open(REPO + 'config/fym-adds-dec11-v12521.json'))
ADD = 'dec11-v12521'; PIN = 'V12521PIN/'; RAW = 'V12521RAW/'
dec = json.JSONDecoder()
def load(p):
    h = open(p).read(); i = h.index('const D=') + 8; D, e = dec.raw_decode(h[i:]); return h, i, e + i, D
def dump(h, i, end, D): return h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
def kmeans_faces(im, k=6, minw=.05):
    a = np.asarray(im.resize((120, 100))).astype(float).reshape(-1, 3) / 255; a = a[~(a.min(1) > .82)]
    L = rgb2lab(a.reshape(-1, 1, 3)).reshape(-1, 3); km = KMeans(n_clusters=k, n_init=3, random_state=0).fit(L)
    cnt = np.bincount(km.labels_, minlength=k) / len(L); out = []
    for j in np.argsort(-cnt):
        if cnt[j] < minw: continue
        rgb = np.clip(lab2rgb(km.cluster_centers_[j].reshape(1, 1, 3)).reshape(3), 0, 1)
        out.append(['#%02x%02x%02x' % tuple(int(round(v * 255)) for v in rgb), round(float(cnt[j]), 3)])
    return out
def webp(im, q):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6); return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
h, i, end, D = load(P)
if any((t.get('add') == ADD) for t in D['tiles'].values()): sys.exit('already applied')
assert h.count('Find Your Mat-ch 1.25.20') == 1
T, M, S, TV = D['tiles'], D['mats'], D['sets'], D['tv']
RK = json.load(open(B + '/c/rk.json')); assert len(RK['rank']) == len(S) == len(RK['cr'])
for n_, s in enumerate(S): s['rank'] = RK['rank'][n_]; s['cr'] = RK['cr'][n_]
INL = {}; colour_sets = {}; groups = {}; NEWS = []
os.makedirs(B + '/t12521', exist_ok=True)
tmpl = next(s for s in S if s.get('cat') and not s['m'] and not s.get('hid'))
for x in SPEC['tiles']:
    key, slug = x['key'], x['slug']
    assert key not in T and not any(s['slug'] == slug for s in S), key
    assert not MW.bad(x['name']), x['name']
    fim = Image.open(REPO + x['img']).convert('RGB'); fim.thumbnail((1000, 1000), Image.LANCZOS)
    fim.save(f'{B}/t12521/{slug}.jpg', quality=86)
    S_ = min(fim.size); sq = fim.crop(((fim.width - S_) // 2, (fim.height - S_) // 2, (fim.width + S_) // 2, (fim.height + S_) // 2)).resize((170, 170), Image.LANCZOS)
    PK = 'p12521' + hashlib.md5(slug.encode()).hexdigest()[:10]; INL[PK] = webp(sq, 58)   # 170px q58: 25 thumbs at 300px q72 were 81 KB and took the first screen to 2.02 MB (gate [175] limit 2 MB)
    T[key] = dict(full=PIN + f't12521/{slug}.jpg', n=x['name'], bn=x['bn'], u=x['u'], dc=x['dc'], pa=True, nc=False, rt=False, pile=PK, cat=True, src=x['img'], add=ADD, u0=x['u0'])
    if x.get('bf'): T[key]['bf'] = x['bf']
    s = {k_: v for k_, v in tmpl.items() if k_ not in ('cr', 'fp', 'fz', 'sb', 'hid', 'tag', 'album')}
    s.update(slug=slug, name=x['name'], maker=x['bn'], tile=key, tc=x['tc'], m=[], album='', tag='', cat=True, rank=list(tmpl['rank']), cr=[])
    S.append(s); NEWS.append(len(S) - 1)
    TV['backs'][slug] = {'b': x['back']['b']}; TV['pt'][key] = x['pt']
    for g_ in x['group']: groups.setdefault(g_, []).append(x['name'])
    colour_sets[slug] = {'sw': kmeans_faces(fim), 'tone': None, 'src': 'photo (listing photo, adds12521)', 'back': x['back']['b']}
j = h.index('const BACKG=') + len('const BACKG='); BG, bend = dec.raw_decode(h[j:]); bend += j
for g, names in groups.items():
    assert g in BG, g
    for n in names:
        if n not in BG[g]: BG[g].append(n)
h = h[:j] + json.dumps(BG, ensure_ascii=False) + h[bend:]
i = h.index('const D=') + 8; _, e2 = dec.raw_decode(h[i:]); end = i + e2
C = json.load(open(REPO + 'config/fym-colour-oct25.json')); C['sets'].update(colour_sets)
json.dump(C, open(REPO + 'config/fym-colour-oct25.json', 'w'), indent=0, ensure_ascii=False)
h = dump(h, i, end, D); open(P, 'w').write(h)
def tmpdir():
    t = tempfile.mkdtemp()
    for f in os.listdir(B):
        if f not in ('index.html', 'c'): os.symlink(os.path.join(B, f), os.path.join(t, f))
    os.symlink(B, os.path.join(t, 'V12521PIN')); shutil.copy(P, t + '/index.html'); return t
def run(script, t):
    r = subprocess.run([sys.executable, REPO + script, t], capture_output=True, text=True)
    print('  ', script, '->', (r.stdout.strip().splitlines() or [''])[-1][:200])
    if r.returncode: print(r.stderr[-2000:]); sys.exit('ranker failed: ' + script)
t = tmpdir(); run('builder/fym_fix_oct25/v85_colorrank.py', t)
_, _, _, D2 = load(t + '/index.html'); shutil.rmtree(t)
crs = {s2['slug']: s2['cr'] for s2 in D2['sets'] if s2['slug'] in colour_sets}
h, i, end, D = load(P)
for s2 in D['sets']:
    if s2['slug'] in crs: s2['cr'] = crs[s2['slug']]; assert s2['cr'], s2['slug']
open(P, 'w').write(dump(h, i, end, D))
t = tmpdir(); run('builder/fym_fix_nov07/tilerank_v118.py', t)
h2, i2, e2, D2 = load(t + '/index.html'); shutil.rmtree(t)
RK = {'rank': [s2.pop('rank') for s2 in D2['sets']], 'cr': [s2.pop('cr') for s2 in D2['sets']]}
json.dump(RK, open(B + '/c/rk.json', 'w'), separators=(',', ':'))
h = dump(h2, i2, e2, D2)
a = 'MC["m/990001.webp"]='; assert h.count(a) == 1
k = h.index('/*FYMLAZY*/'); k = h.index('</script>', k) + len('</script>')
h = h[:k] + '<script>/*adds12521*/' + ''.join('window.IMG[' + json.dumps(kk) + ']=' + json.dumps(v) + ';' for kk, v in INL.items()) + '</script>' + h[k:]
cm = re.search(r'CFG=(\{"v":1,"bases":)', h); ci = cm.start(1); cfg, ce = dec.raw_decode(h[ci:]); ce += ci
cfg['rkb'] = [PIN + 'c/', RAW + 'c/']
h = h[:ci] + json.dumps(cfg, separators=(',', ':'), ensure_ascii=False) + h[ce:]
h = h.replace('Find Your Mat-ch 1.25.20', 'Find Your Mat-ch 1.25.21', 1)
# BCX (big-catalog brand cap 2) is NOT set for Maven: with cap 2 the cap re-orders Maven's sets in a price-filtered mat deck out of tile-rank order (gate [166b], 9 failures); the default cap (6 of the first 30, never two in a row) applies, like Sweet Jojo's 30 sets.
open(P, 'w').write(h)
# repo records
BC = json.load(open(REPO + 'config/tableview-back-colors.json'))
for x in SPEC['tiles']: BC[x['slug']] = {'back': x['back']['b'], 'src': 'Dec 11 v12521: ' + x['back']['b_why']}
json.dump(BC, open(REPO + 'config/tableview-back-colors.json', 'w'), indent=1, ensure_ascii=False)
TF = json.load(open(REPO + 'builder/fym_flags/tile_photo_flags.json'))
for x in SPEC['tiles']: TF[x['slug']] = {'name': x['name'], 'maker': x['bn'], 'flag': 'ok', 'note': 'Dec 11 v12521 add: Maven listing photo, clean bright background, cropped to the tiles (colour untouched)', 'photo': PIN + f"t12521/{x['slug']}.jpg"}
json.dump(TF, open(REPO + 'builder/fym_flags/tile_photo_flags.json', 'w'), indent=1, ensure_ascii=False)
ST = json.load(open(REPO + 'config/fym-stock.json'))
for x in SPEC['tiles']: ST['items'][f"t:{x['key']}"] = {'in': True, 'how': 'Maven WooCommerce Store API read Dec 11 2026 (is_in_stock)', 'price': x['pt'][0]}
json.dump(ST, open(REPO + 'config/fym-stock.json', 'w'), indent=0, ensure_ascii=False)
print('added', len(SPEC['tiles']), 'sets; new set indexes', NEWS[0], '-', NEWS[-1])
