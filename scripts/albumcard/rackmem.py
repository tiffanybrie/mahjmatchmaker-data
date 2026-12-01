"""Racks follow the mat (Tiffany Dec 1 12:08 + 12:19pm), shared by every album builder.
lookup(brand, name, m, exclude) -> her saved racks (config/mat-rack-memory.json, then config/mat-racks-picks.json), else the racks
the mat carried on any published album card (assets/cards/*/manifest.json, most used), else None. 'pick:<family>' entries are
resolved from the mat photo. fix(racks) swaps Bird & Bamboo Carrot for Peace Love Mahjong Oak (never Carrot for a natural tone)."""
import json, glob, collections, os, sys
R = '/home/claude/mahjmatchmaker-data/'
sys.path.insert(0, R + 'scripts/albumcard')
MEM = json.load(open(R + 'config/mat-rack-memory.json'))['mats']
for _k, _v in json.load(open(R + 'config/mat-racks-picks.json')).items():
    if isinstance(_v, dict) and _v.get('mat') and _v.get('racks'):
        _b, _n = ('Oh My Mahjong', _v['mat'][14:]) if _v['mat'].startswith('Oh My Mahjong ') else _v['mat'].split(' ', 1)
        MEM.setdefault(f"{_b}|{_n}", {'racks': _v['racks']})
def _past(skip):
    P = {}
    for f in glob.glob(R + 'assets/cards/*/manifest.json'):
        if skip and f'/{skip}/' in f: continue
        try: M = json.load(open(f))
        except Exception: continue
        L = M if isinstance(M, list) else (M.get('cards') if isinstance(M, dict) else None)
        for c in (L if isinstance(L, list) else []):
            if isinstance(c, dict) and c.get('mat_racks') and c.get('brand') and c.get('mat'):
                P.setdefault(f"{c['brand']}|{c['mat']}", collections.Counter())[tuple(c['mat_racks'])] += 1
    return P
FAM = {'navy': ('Navy', 'Indigo', 'Dark Blue', 'Admiral'), 'teal': ('Teal', 'Lagoon', 'Jade', 'Peacock', 'Tiffany', 'Mermaid'),
       'pink': ('Pink', 'Peony', 'Flamingo', 'Mauve', 'Magenta', 'Coral'), 'blue': ('Blue', 'Indigo', 'Navy', 'Cornflower', 'Periwinkle'),
       'lightblue': ('Light Blue', 'Powder Blue', 'Macaron Blue', 'Sky', 'Periwinkle', 'Cornflower', 'Slate Blue'),
       'brightblue': ('French Blue', 'Dark Blue', 'Indigo Blue', 'Harbor Blue', 'Turquoise', 'Cornflower'),
       'green': ('Green', 'Kelly', 'Basil', 'Avocado', 'Moss', 'Matcha', 'Lime', 'Pistachio', 'Jade'),
       'lightgreen': ('Pistachio', 'Matcha', 'Macaron Green', 'Sage', 'Icy Mint', 'Seafoam', 'Light Green')}
def resolve(lst, m, exclude, pref=None):
    import numpy as _n
    from scipy.cluster.vq import kmeans2
    from skimage.color import deltaE_ciede2000, rgb2lab
    import matpick as _mp
    out = []
    im = m.convert('RGB').copy(); im.thumbnail((220, 220)); a = _n.asarray(im).reshape(-1, 3) / 255.; a = a[a.min(1) < .95]
    lab = rgb2lab(a[None])[0]; _n.random.seed(0); c, l = kmeans2(lab, 8, minit='++', seed=0); cnt = _n.bincount(l, minlength=8) / len(l)
    pool = {('Bird & Bamboo ' + k): v for k, v in _mp.BBL.items() if k not in _mp.EXTRA}
    pool.update({k: v for k, v in _mp.BBL.items() if k in _mp.EXTRA}); pool.update({k: _mp._lab(v) for k, v in (pref or {}).items()})
    for l_ in lst:
        if not l_.startswith('pick:'): out.append(l_); continue
        ws = FAM[l_[5:]]; cand = {k: v for k, v in pool.items() if any(w.lower() in k.lower() for w in ws) and 'Carrot' not in k and k not in exclude + out}
        best = min(((deltaE_ciede2000(c[i], v) / (0.5 + cnt[i]), k) for i in range(8) if cnt[i] >= .02 for k, v in cand.items()), default=None)
        if not best: raise SystemExit(f'no {l_} rack candidates')
        out.append(best[1])
    return out
_PAST = None
def lookup(brand, name, m, exclude, skip_album=None, pref=None):
    global _PAST
    k = f'{brand}|{name}'
    if MEM.get(k): return resolve(list(MEM[k]['racks']), m, list(exclude), pref)
    if _PAST is None: _PAST = _past(skip_album)
    if _PAST.get(k): return list(_PAST[k].most_common(1)[0][0])
    return None
def fix(racks): return ['Peace Love Mahjong Oak' if r == 'Bird & Bamboo Carrot' else r for r in racks]
