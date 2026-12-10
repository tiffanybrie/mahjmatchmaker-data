"""FYM 1.25.18 (Dec 10 2026): Oh My Mahjong Year of the Goat tile set + Year of the Goat mat, on top of live 1.25.17 (FAST-LOAD form).
Spec config/fym-adds-dec10-v12518.json. Pattern: builder/fym_fix_dec05/adds12514.py (tile + mat adds, colour records, rank) adapted to the
fast-load build (builder/fym_fastload.py): photos are NOT repacked into chunks; like builder/fym_fix_dec10/kerry_photo.py
  * the mat photo is an inline MC seed m/990011.webp (next free special single file) + a new IMG thumb key set right after the
    /*FYMLAZY*/ runtime script; the Goat pile thumb is set there too;
  * the tile close-up (T.full = the approved split 5x5) and the match-card circle (T.cf) are files t12518/*.jpg in this release folder,
    addressed through the V12518PIN/ placeholder (pin12518.py swaps it for the jsDelivr commit URL after the assets commit);
  * the mat rankings (D.sets[i].rank / .cr) live in c/rk.json: a NEW rk.json ships in this release folder (fym-v125-18/c/rk.json) with the
    Goat set's own rank/cr and the new mat colour-ranked into every set. The runtime reads it from CFG.rkb (pinned bases of THIS release),
    the photo chunks still come from CFG.bases (fym-v125-16 @6607872d). The runtime change is a backward-compatible getJSON(rel,b,n,bases).
Rank flow (on a temp copy whose D carries rank/cr from rk.json): new set rank = template catalog rank + new mat; s.cr from
v85_colorrank (adds12514 way); new mat placed in every set's rank/cr by v104rank (STUCK = the new mat only, rank12514 way); split set ->
v95_matrank --only year-of-the-goat (bsw, gate [76]); the Goat's s.rank = its own cr order then the rest; D.tso by tilerank_v118.
Also: material words (Tiffany Dec 10 11:24am): every mat / tile / set display name scrubbed (scripts/checks/material_words.py scrub()).
Usage: python3 adds12518.py <build_dir>   (build_dir holds index.html = copy of 1.25.17 and c/rk.json = copy of fym-v125-16/c/rk.json)"""
import sys, os, io, json, base64, hashlib, re, tempfile, shutil, subprocess, contextlib
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
from skimage.color import rgb2lab, lab2rgb
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
sys.path.insert(0, REPO + 'scripts/colors'); sys.path.insert(0, REPO + 'scripts/checks')
_ba = open(REPO + 'scripts/colors/build_accents.py').read(); _ns = {'__file__': REPO + 'scripts/colors/build_accents.py', '__doc__': ''}
exec(compile(_ba[:_ba.index("\nout = {'by'")], 'build_accents(defs)', 'exec'), _ns); measure = _ns['measure']
from families import read_image
import material_words as MW
B = os.path.abspath(sys.argv[1]); P = B + '/index.html'
SPEC = json.load(open(REPO + 'config/fym-adds-dec10-v12518.json'))
ADD = 'dec10-v12518'; PIN = 'V12518PIN/'; RAW = 'V12518RAW/'; MCF = 'm/990011.webp'
# Dec 10 QA round (r2): the Goat set + the Goat mat are a true pair (Tiffany Oct 26 rule: tiles + mat are one same-named collection).
# Written BEFORE the rankers: v104rank (protected leading block) and tilerank_v118 (+0.30 in the mat door's tile deck) read it.
CO_P = REPO + 'config/fym-coordinated.json'; CO = json.load(open(CO_P))
CO['year-of-the-goat'] = [SPEC['mats'][0]['key']]
CO['_src']['year-of-the-goat'] = ("OMM: the Year of the Goat collection (Heirloom Edition) sells the tile set with this mat; tiles + mat are one "
                                  "same-named collection (FYM 1.25.18, Dec 10). Her Goat album order (round 2, Dec 10 11:24am) has this mat #1, "
                                  "so it leads without a _top3 lead.")
json.dump(CO, open(CO_P, 'w'), indent=1, ensure_ascii=False)
TO = {'teal': 'blue', 'earthy': 'dark', 'brown': 'dark', 'gold': 'yellow'}
dec = json.JSONDecoder()


def load(p):
    h = open(p).read(); i = h.index('const D=') + 8; D, e = dec.raw_decode(h[i:]); return h, i, e + i, D


def dump(h, i, end, D): return h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]


def kmeans_sw(im, k=8, minw=.03):   # same as v98_matflat / kerry_photo.py
    a = np.asarray(im.convert('RGB').resize((72, 72))).astype(float).reshape(-1, 3) / 255; a = a[~(a.min(1) > .94)]
    L = rgb2lab(a.reshape(-1, 1, 3)).reshape(-1, 3); km = KMeans(n_clusters=k, n_init=3, random_state=0).fit(L)
    cnt = np.bincount(km.labels_, minlength=k) / len(L); out = []
    for j in np.argsort(-cnt):
        if cnt[j] < minw: continue
        rgb = np.clip(lab2rgb(km.cluster_centers_[j].reshape(1, 1, 3)).reshape(3), 0, 1)
        out.append(['#%02x%02x%02x' % tuple(int(round(x * 255)) for x in rgb), round(float(cnt[j]), 3)])
    return out


def kmeans_faces(im, k=6, minw=.05):   # adds12514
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
if any((t.get('add') == ADD) for t in D['tiles'].values()): sys.exit('already applied (tile with add ' + ADD + ' present)')
assert h.count('Find Your Mat-ch 1.25.17') == 1
T, M, S, TV = D['tiles'], D['mats'], D['sets'], D['tv']
RK = json.load(open(B + '/c/rk.json')); assert len(RK['rank']) == len(S) == len(RK['cr'])
for n_, s in enumerate(S): s['rank'] = RK['rank'][n_]; s['cr'] = RK['cr'][n_]
INL = {}; colour_mats = {}; colour_sets = {}

# 1. mat (inline MC seed + thumb)
x = SPEC['mats'][0]; key = x['key']; assert key not in M and '#' not in key
im = Image.open(REPO + x['img']).convert('RGB'); big = im.copy(); big.thumbnail((640, 640), Image.LANCZOS)
th = big.copy(); th.thumbnail((150, 150), Image.LANCZOS)
TH = 'm12518' + hashlib.md5(key.encode()).hexdigest()[:8]; INL[TH] = webp(th, 72); FULL = webp(big, 78)   # 640px q78: the fast-load first screen is at ~1.98 of its 2 MB budget (gate [175])
path = tempfile.mktemp(suffix='.png'); big.save(path)
sh = {}
for fam, p in measure(path): fam = TO.get(fam, fam); sh[fam] = sh.get(fam, 0) + p
fams = [c for c, p in sorted(sh.items(), key=lambda kv: -kv[1]) if p >= 8][:4] or [max(sh, key=sh.get)]
o = dict(n=x['name'], bn=x['bn'], b=x['bn'], u=x['u'], dc=x['dc'], pa=x['pa'], nc=False, rt=False, c=False, ml=False,
         f=MCF, th=TH, w=big.width, h=big.height, ms=kmeans_sw(big), src='adds-dec10', add=ADD, u0=x['u0'],
         mf=fams, mt=list(range(len(fams))), sh=[round(sh.get(c, 0), 1) for c in fams], hol=False, alt=x['alt'])
if x.get('oos'): o['oos'] = 1
if x.get('pre'): o['pre'] = 1
M[key] = o; D['order'].append(key); NEWM = len(D['order']) - 1
TV['cls'][key] = x['cls']; TV['pm'][key] = x['pm']
_, tone, _ = read_image(path); colour_mats[key] = {'sw': o['ms'], 'tone': tone}; os.remove(path)
print('mat', o['n'], '| index', NEWM, '| mf', fams, 'sh', o['sh'], '| ms', o['ms'][:4], '| tone', tone)

# 2. tile set
x = SPEC['tiles'][0]; tkey, slug = x['key'], x['slug']; assert tkey not in T and not any(s['slug'] == slug for s in S)
os.makedirs(B + '/t12518', exist_ok=True)
shutil.copyfile(REPO + x['full_img'], B + f'/t12518/{slug}.jpg'); shutil.copyfile(REPO + x['circle_img'], B + f'/t12518/{slug}-circle.jpg')
cim = Image.open(REPO + x['pile_img']).convert('RGB'); S_ = min(cim.size)
sq = cim.crop(((cim.width - S_) // 2, (cim.height - S_) // 2, (cim.width + S_) // 2, (cim.height + S_) // 2)).resize((300, 300), Image.LANCZOS)
PK = 'p12518' + hashlib.md5(slug.encode()).hexdigest()[:10]; INL[PK] = webp(sq, 72)
T[tkey] = dict(full=PIN + f't12518/{slug}.jpg', n=x['name'], bn=x['bn'], u=x['u'], dc=x['dc'], pa=x['pa'], nc=False, rt=False, pile=PK, cat=True,
               src=x['src'], add=ADD, u0=x['u0'], split=x['split'], bf=x['bf'], tw=x['tw'], cf=PIN + f't12518/{slug}-circle.jpg')
if x.get('pre'): T[tkey]['pre'] = 1
if x.get('oos'): T[tkey].update(oos=1, so=1)
tmpl = next(s for s in S if s.get('cat') and not s['m'] and not s.get('hid') and s['slug'] != slug)
s = dict(slug=slug, name=x['name'], maker=x['bn'], tile=tkey, tc=x['tc'], m=[], cat=True, album='', tag='')
s['rank'] = list(tmpl['rank']) + [NEWM]; s['cr'] = []
S.append(s); NS = len(S) - 1
for s2 in S[:-1]:
    if NEWM not in s2['rank']: s2['rank'].append(NEWM)
TV['backs'][slug] = {'b': x['back']['b']}; TV['pt'][tkey] = x['pt']
fim = Image.open(REPO + x['full_img']).convert('RGB'); faces = fim.crop((0, 0, fim.width // 2, fim.height))
colour_sets[slug] = {'sw': kmeans_faces(faces), 'tone': None, 'src': 'photo (faces half of the split, adds12518)', 'back': x['back']['b']}
print('set', s['name'], '| index', NS, '| rank template', tmpl['slug'], '| faces sw', colour_sets[slug]['sw'])

# 2b. Table view class for the 11 Maison Mahj mats that never had one (gate [169]/[173] failed on 1.25.17): spec tableview_cls
for k_, v_ in SPEC.get('tableview_cls', {}).items():
    if k_.startswith('_'): continue
    assert k_ in M and not M[k_].get('hid') and k_ not in TV['cls'], k_
    TV['cls'][k_] = v_[0]
    if v_[0] == 'C': TV['why'][k_] = v_[1]

# 3. BACKG groups
j = h.index('const BACKG=') + len('const BACKG='); BG, bend = dec.raw_decode(h[j:]); bend += j
for g in x['group']:
    assert g in BG, g
    if x['name'] not in BG[g]: BG[g].append(x['name'])
h = h[:j] + json.dumps(BG, ensure_ascii=False) + h[bend:]
i = h.index('const D=') + 8; _, e2 = dec.raw_decode(h[i:]); end = i + e2

# 4. material words: display names only (keys, links, data untouched)
SCRUB = []
for k, m in M.items():
    if MW.bad(m.get('n')): nn = MW.scrub(m['n']); SCRUB.append(('mat', k, m['n'], nn)); m['n'] = nn
for k, t in T.items():
    if MW.bad(t.get('n')): nn = MW.scrub(t['n']); SCRUB.append(('tile', k, t['n'], nn)); t['n'] = nn
for s2 in S:
    if MW.bad(s2.get('name')): SCRUB.append(('set', s2['slug'], s2['name'], MW.scrub(s2['name']))); s2['name'] = MW.scrub(s2['name'])
print('material words scrubbed:', len(SCRUB), '(mats', sum(1 for r in SCRUB if r[0] == 'mat'), ')')

# colour records (config/fym-colour-oct25.json) before the rankers read them
C = json.load(open(REPO + 'config/fym-colour-oct25.json')); C['sets'].update(colour_sets); C['mats'].update(colour_mats)
json.dump(C, open(REPO + 'config/fym-colour-oct25.json', 'w'), indent=0, ensure_ascii=False)
h = dump(h, i, end, D); open(P, 'w').write(h)


# 5. rankings on a temp copy (D with rank/cr; V12518PIN -> the build dir so v95 reads the split photo)
def tmpdir():
    t = tempfile.mkdtemp()
    for f in os.listdir(B):
        if f not in ('index.html', 'c'): os.symlink(os.path.join(B, f), os.path.join(t, f))
    os.symlink(B, os.path.join(t, 'V12518PIN')); shutil.copy(P, t + '/index.html'); return t


def run(script, t, *a):
    r = subprocess.run([sys.executable, REPO + script, t] + list(a), capture_output=True, text=True)
    print('  ', script, '->', (r.stdout.strip().splitlines() or [''])[-1][:200])
    if r.returncode: print(r.stderr[-2000:]); sys.exit('ranker failed: ' + script)


t = tmpdir()
run('builder/fym_fix_oct25/v85_colorrank.py', t)   # cr for the new set only (adds12514 way)
_, _, _, D2 = load(t + '/index.html'); shutil.rmtree(t)
h, i, end, D = load(P); D['sets'][NS]['cr'] = next(s2['cr'] for s2 in D2['sets'] if s2['slug'] == slug)
open(P, 'w').write(dump(h, i, end, D))
t = tmpdir()
src = open(REPO + 'builder/fym_fix_oct30/v104rank.py').read()
a = "STUCK = {OI[k] for k, m in M.items() if not m.get('hid') and seen[k] and tail[k] <= TAIL}"; assert src.count(a) == 1
src = src.replace(a, "STUCK = {OI[k] for k, m in M.items() if not m.get('hid') and m.get('add') in ('" + ADD + "',)}")
b = 'STUCK |= _blk'; assert src.count(b) == 1; src = src.replace(b, '_blk = set()')
fp = t + '/_v104_12518.py'; _R = "REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))"; assert src.count(_R) == 1
open(fp, 'w').write(src.replace("REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))", 'REPO = ' + repr(REPO.rstrip('/'))))
r = subprocess.run([sys.executable, fp, t], capture_output=True, text=True); print('   v104rank (STUCK = new mat) ->', r.stdout.strip().splitlines()[-1:] or r.stderr[-1500:])
if r.returncode: sys.exit(r.stderr[-2000:])
# v95 for the Goat only, two set-specific changes (Dec 10 check: stock v95 put cognac leather / autumn plaids first, the Goat's own mat at
# #189 and 1 of her 63 round-2 album mats in the top 50): (a) the photo is faces | backs side by side (5 + 5 columns, W/H 1.53), so the
# faces-left / backs-right branch is used instead of 'grid-block' (W/H < 2 rule written for back grids); (b) back share BW .3 instead
# of .8: Tiffany Dec 9 10:51pm on THIS set: "oak pulls goldenrod; don't lean on masculine wood albums", start from pinks/purples.
# Result: OMM Lotus Cove, Heron, Year of the Goat first, then pinks/lilacs; the oak still counts (bsw keeps it).
v95 = open(REPO + 'builder/fym_fix_oct25/v95_matrank.py').read()
for a_, b_ in (("PEN, MOTIF, BW = 6.0, 15.0, .8", "PEN, MOTIF, BW = 6.0, 15.0, (.3 if ONLY == ['" + slug + "'] else .8)"),
               ("elif GRID.search(s['name']) or W / H < 2:", "elif GRID.search(s['name']) or (W / H < 2 and s['slug'] != '" + slug + "'):"),
               ("REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))", 'REPO = ' + repr(REPO.rstrip('/')))):
    assert v95.count(a_) == 1, a_; v95 = v95.replace(a_, b_)
v95 = v95.replace("PEN, MOTIF, BW = 6.0, 15.0, (.3", "ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None\nPEN, MOTIF, BW = 6.0, 15.0, (.3", 1)
open(t + '/_v95_12518.py', 'w').write(v95)
r = subprocess.run([sys.executable, t + '/_v95_12518.py', t, '--only', slug], capture_output=True, text=True); print('   v95 (Goat: split branch, BW .3) ->', r.stdout.strip().splitlines()[-1:])
if r.returncode: sys.exit(r.stderr[-2000:])
h2, i2, e2, D2 = load(t + '/index.html')
g = D2['sets'][NS]; assert g['slug'] == slug and g.get('bsw'), 'v95 did not rank the Goat (no bsw)'
g['rank'] = list(g['cr']) + [j_ for j_ in g['rank'] if j_ not in set(g['cr'])]   # the Goat's own colour order first
OI2 = {k_: n_ for n_, k_ in enumerate(D2['order'])}
_top = CO.get('_top3', {}).get(slug, {}).get('lead', [])   # v92: _top3 lead mats first (none for the Goat), then the coordinated mats
front = [OI2[m_] for m_ in _top + CO[slug] if m_ in OI2 and not D2['mats'][m_].get('hid')]
for f_ in ('cr', 'rank'): g[f_] = front + [j_ for j_ in g[f_] if j_ not in front]
for kb in D2['mats']:   # double-sided mats: side B right after side A (gate [78], v104rank glue)
    if kb.endswith('#side-b') and kb.split('#')[0] in OI2:
        ja, jb = OI2[kb.split('#')[0]], OI2[kb]
        for f_ in ('rank', 'cr'):
            L_ = g[f_]
            if ja in L_ and jb in L_: L_.remove(jb); L_.insert(L_.index(ja) + 1, jb)
open(t + '/index.html', 'w').write(dump(h2, i2, e2, D2))
run('builder/fym_fix_nov07/tilerank_v118.py', t)
h2, i2, e2, D2 = load(t + '/index.html'); shutil.rmtree(t)
for s2 in D2['sets']: assert NEWM in s2['rank'], s2['slug']
RK = {'rank': [s2.pop('rank') for s2 in D2['sets']], 'cr': [s2.pop('cr') for s2 in D2['sets']]}
json.dump(RK, open(B + '/c/rk.json', 'w'), separators=(',', ':'))
h = dump(h2, i2, e2, D2)
print('new mat in cr of', sum(1 for c in RK['cr'] if NEWM in c), 'sets; Goat cr top 8:', [D2['mats'][D2['order'][j_]]['n'] + ' | ' + D2['mats'][D2['order'][j_]]['bn'] for j_ in RK['cr'][NS][:8]])

# 6. page: MC seed, inline thumbs after the runtime, rk bases of this release, version
a = 'MC["m/990001.webp"]='; assert h.count(a) == 1
h = h.replace(a, 'MC[' + json.dumps(MCF) + ']=' + json.dumps(FULL) + ';' + a, 1)
k = h.index('/*FYMLAZY*/'); k = h.index('</script>', k) + len('</script>')
h = h[:k] + '<script>/*adds12518*/' + ''.join('window.IMG[' + json.dumps(kk) + ']=' + json.dumps(v) + ';' for kk, v in INL.items()) + '</script>' + h[k:]
cm = re.search(r'CFG=(\{"v":1,"bases":)', h); ci = cm.start(1); cfg, ce = dec.raw_decode(h[ci:]); ce += ci
cfg['rkb'] = [PIN + 'c/', RAW + 'c/']
h = h[:ci] + json.dumps(cfg, separators=(',', ':'), ensure_ascii=False) + h[ce:]
# runtime: rankings from CFG.rkb when set (this release's rk.json), photo chunks from CFG.bases
R_OLD = ["function getJSON(rel,b,n){b=b||0;n=n||0;var u=CFG.bases[b]+rel;",
         "if(b+1<CFG.bases.length)return getJSON(rel,b+1,0);",
         "return getJSON(rel,0,n+1);});",
         "return rkP=getJSON(CFG.rk).then(",
         "for(var b=0;b<CFG.bases.length;b++){try{var x=new XMLHttpRequest();x.open('GET',CFG.bases[b]+CFG.rk,false);"]
R_NEW = ["function getJSON(rel,b,n,BS){b=b||0;n=n||0;BS=BS||CFG.bases;var u=BS[b]+rel;",
         "if(b+1<BS.length)return getJSON(rel,b+1,0,BS);",
         "return getJSON(rel,0,n+1,BS);});",
         "return rkP=getJSON(CFG.rk,0,0,CFG.rkb).then(",
         "for(var RB=CFG.rkb||CFG.bases,b=0;b<RB.length;b++){try{var x=new XMLHttpRequest();x.open('GET',RB[b]+CFG.rk,false);"]
for ro, rn in zip(R_OLD, R_NEW): assert h.count(ro) == 1, ro; h = h.replace(ro, rn, 1)
h = h.replace('Find Your Mat-ch 1.25.17', 'Find Your Mat-ch 1.25.18', 1)
# Dec 10 QA (390px): the 'Shop your match' list is a one-column grid whose track grew to a sub-line's max-content (em.alt nowrap):
# 414px with the Goat mat, Shop buttons + 'Text or email me this list' cut off (1px over already in 1.25.17). Track capped at the
# container (minmax(0,1fr)); names / brand / code links wrap, em.alt ellipsizes inside .tx (min-width:0).
a = '.shop{display:grid;gap:6px}'; assert h.count(a) == 1
h = h.replace(a, '.shop{display:grid;gap:6px;grid-template-columns:minmax(0,1fr)}.si .tx b,.si .tx small,.si .tx a.dc{overflow-wrap:anywhere}', 1)
# prices >= 1000 print with a thousands comma ($2,500): money() (the one formatter; two scripts each define it)
a = "const money=v=>'$'+(Math.round(v)===v?v:v.toFixed(2));"; assert h.count(a) == 2
h = h.replace(a, "const money=v=>'$'+String(Math.round(v)===v?v:v.toFixed(2)).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');")
open(P, 'w').write(h)
if not os.path.lexists(B + '/V12518PIN'): pass   # no symlink in the committed folder: the page is pinned before it is used
json.dump({'scrubbed': [list(r) for r in SCRUB]}, open(REPO + 'config/fym-material-words-scrub-v12518.json', 'w'), indent=1, ensure_ascii=False)

# 7. repo records
FL = json.load(open(REPO + 'builder/fym_flags/mat_photo_flags.json')); LK = json.load(open(REPO + 'builder/fym_flags/locks.json'))
x = SPEC['mats'][0]; o = D2['mats'][x['key']]
FL[x['key']] = {'name': x['name'], 'brand': x['bn'], 'flag': 'ok', 'note': 'Dec 10 v12518 add: OMM flat top-down mat photo (album adds, white space trimmed); inline m/990011.webp'}
LK['mats'][x['key']] = {k_: o.get(k_) for k_ in ('n', 'bn', 'f', 'th', 'rt', 'mf', 'mt')}; LK['mats'][x['key']]['hid'] = bool(o.get('hid'))
nl = 0
for kind, k_, old, new in SCRUB:   # material words: the locked display name follows her Dec 10 rule
    _was = lambda v: v == old or re.sub(r'\s+', ' ', re.sub(r'\s+\)', ')', re.sub(r'\(\s+', '(', v or ''))).strip() == new  # old, or the r1 scrub ('Betty (Pastel Floral )')
    if kind == 'mat' and k_ in LK['mats'] and _was(LK['mats'][k_].get('n')): LK['mats'][k_]['n'] = new; nl += 1
    if kind == 'mat' and k_ in FL and _was(FL[k_].get('name')): FL[k_]['name'] = new
print('locks: mat names scrubbed', nl)
json.dump(FL, open(REPO + 'builder/fym_flags/mat_photo_flags.json', 'w'), indent=1, ensure_ascii=False)
json.dump(LK, open(REPO + 'builder/fym_flags/locks.json', 'w'), indent=1, ensure_ascii=False)
BC = json.load(open(REPO + 'config/tableview-back-colors.json'))
x = SPEC['tiles'][0]; assert BC[x['slug']]['back'] == x['back']['b']; BC[x['slug']]['src'] += '' if 'in FYM from 1.25.18' in BC[x['slug']]['src'] else '; in FYM from 1.25.18 (Dec 10, adds12518)'
json.dump(BC, open(REPO + 'config/tableview-back-colors.json', 'w'), indent=1, ensure_ascii=False)
ST = json.load(open(REPO + 'config/fym-stock.json'))
for kd, xx, pk in (('m', SPEC['mats'][0], 'pm'), ('t', SPEC['tiles'][0], 'pt')):
    ST['items'][f"{kd}:{xx['key']}"] = {'in': not xx.get('oos'), 'how': 'NOT read from the store (ohmymahjong.com blocked from the shell Dec 10): preorder opened Dec 10 10am CT (config/brand-watch-curated.json); config/fym-adds-dec10-v12518.json', 'price': xx[pk][0]}
json.dump(ST, open(REPO + 'config/fym-stock.json', 'w'), indent=0, ensure_ascii=False)
print('done; build', B)
