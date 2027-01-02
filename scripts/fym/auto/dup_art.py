#!/usr/bin/env python3
"""Same-artwork check against the WHOLE app (Dec 23).

build.py only compared new mats with each other, so a new listing of a design already in the app (Red Dirt Rivalry =
Red Rock Rally, Imperial Jewel Box = Gilded Jewel Estate) reached independent QA twice. This compares every mat added in
this release with every mat already in the app, on the app's own thumbnails (trimmed, centre square):
  a twin = 9x8 grey hash within 14 bits AND 16x16 RGB mean difference < 12.
Calibrated Dec 23: true twins (0, 10.3) and (12, 7.6); closest different designs (15, 15.4), (12, 21.3), (13, 18.6).
  AND the hue histogram of the coloured pixels (12 bins, L1) < 0.9: the first run pulled Rugido Azul as Rugido Jade
  (hash 1, colour 8.4: same design, blue vs green). Measured: twins 0.0-0.48, colourways 1.49 (Rugido) and 2.0 (Canto).
On a twin it writes the pull into decisions.json (ok False, with the reason), so the next build drops it and build.py
records it in config/fym-auto-dupes.json for good, then exits 3: rebuild. Near misses (colour < 18) are listed for QA.
usage: dup_art.py <gate-new dir> [<work dir>]"""
import sys, os, json, glob, io, base64
import numpy as np
from PIL import Image
G = sys.argv[1]; W = sys.argv[2] if len(sys.argv) > 2 else '/tmp/fymauto'
S = json.load(open(W + '/summary.json')); M = json.load(open(G + '/c/d/m-all.json'))
added = {a['key'].lower().replace('www.', '') for a in S['added'] if a.get('kind') == 'Mat'}
def mkey(k): return k.lower().replace('www.', '')
want = {v['th'] for v in M.values() if v.get('th')}
URI = {}
for f in glob.glob(G + '/c/*.json'):
    try: j = json.load(open(f))
    except Exception: continue
    if isinstance(j, dict):
        for k, u in j.items():
            if k in want and isinstance(u, str) and u.startswith('data:'): URI[k] = u
def trim(im, tol=14):
    g = np.asarray(im.convert('L')).astype(int); mask = g < 255 - tol
    if mask.sum() < 100: return im
    ys, xs = np.where(mask); pad = 4
    return im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)))
def feat(u):
    im = trim(Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGB'))
    w, h = im.size; s = min(w, h); im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
    g = np.asarray(im.convert('L').resize((9, 8), Image.LANCZOS), dtype=np.int16)
    a = np.asarray(im.resize((48, 48)).convert('HSV'), dtype=np.float32) / 255; m = (a[..., 1] > 0.25) & (a[..., 2] > 0.2)
    hh = np.histogram(a[..., 0][m], bins=12, range=(0, 1))[0].astype(np.float32); hh = hh / (hh.sum() or 1)
    return (g[:, 1:] > g[:, :-1]).flatten(), np.asarray(im.resize((16, 16), Image.LANCZOS), dtype=np.float32), hh, float(m.mean())
NEW, OLD = {}, {}
for k, v in M.items():
    u = URI.get(v.get('th'))
    if not u: continue
    (NEW if mkey(k) in added else OLD)[k] = (v.get('n', k),) + feat(u)
missing = [k for k in M if mkey(k) in added and k not in NEW]
if missing: sys.exit(f'DUPART STOPPED: {len(missing)} added mats have no thumbnail in {G}: {missing[:5]}')
twins, near = [], []
for k, (n, dh, c, hh, sf) in NEW.items():
    best = None
    for k2, (n2, dh2, c2, hh2, sf2) in OLD.items():
        b = int((dh != dh2).sum()); cd = float(np.abs(c - c2).mean())
        hd = float(np.abs(hh - hh2).sum()) if min(sf, sf2) > 0.03 else 0.0   # near-grey mats: hue means nothing
        # Jan 1 2027 (QA 1.25.58): Purple Peacock Circle was hash 1 / colour 1.1 and still escaped on hue; near-identical pixels are a twin
        if ((b <= 14 and cd < 12 and hd < 0.9) or (b <= 2 and cd <= 3)) and (best is None or cd < best[1]): best = (b, cd, n2, k2)
        elif cd < 18: near.append((round(cd, 1), b, n, n2))
    if best: twins.append((k, n) + best)
print(f'DUPART: {len(NEW)} added mats compared with {len(OLD)} app mats; twins {len(twins)}; near misses {len(near)}')
for cd, b, n, n2 in sorted(near)[:12]: print(f'  near (for QA): {n[:50]} ~ {n2[:50]} (colour {cd}, hash {b})')
# Dec 25 (QA 1.25.45: a "seconds" listing of a tile set already in the app reached QA): added TILE SETS are compared too, on
# the app's tile piles, but only LISTED for QA, never pulled: classic designs share one look (Classic Luxe ~ Classic Royale II
# hash 5, colour 4.7), so the numbers cannot tell a twin from a sister design. QA judges the listed pairs.
tadd = [a for a in S['added'] if a.get('kind') == 'Tile set']
if tadd:
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import load
        _h, _i, _e, DD = load(G + '-full/index.html'); TT = DD['tiles']
        pw = {v['pile']: k for k, v in TT.items() if v.get('pile')}; PU = {}
        for f in glob.glob(G + '/c/*.json'):
            try: j = json.load(open(f))
            except Exception: continue
            if isinstance(j, dict):
                for kk, u in j.items():
                    if kk in pw and isinstance(u, str) and u.startswith('data:'): PU[pw[kk]] = u
        def tfeat(u):
            im = Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
            im = Image.alpha_composite(bg, im).convert('RGB'); g = np.asarray(im.convert('L').resize((17, 16), Image.LANCZOS), dtype=np.int16)
            return (g[:, 1:] > g[:, :-1]).flatten(), np.asarray(im.resize((24, 24), Image.LANCZOS), dtype=np.float32)
        TF = {k: tfeat(u) for k, u in PU.items()}
        for a in tadd:
            ka = next((k for k in TF if mkey(k) == mkey(a['key'])), None)
            if not ka: print(f"  tile set (for QA): {a['name'][:50]}: no pile image to compare"); continue
            cl = sorted((int((TF[ka][0] != TF[k][0]).sum()), float(np.abs(TF[ka][1] - TF[k][1]).mean()), TT[k]['n'], TT[k]['bn']) for k in TF if k != ka)
            for b, cd, n2, bn2 in [c for c in cl if c[0] <= 16 or c[1] < 10][:3]:
                print(f"  tile set near (for QA): {a['name'][:45]} ~ {n2[:45]} ({bn2}; hash {b}, colour {cd:.1f}): same artwork? pull if so")
    except Exception as e: print(f'  tile set check (for QA) could not run: {e}')
if not twins: print('DUPART PASS'); sys.exit(0)
CAND = {c['id']: c for c in json.load(open(W + '/candidates.json'))['candidates']}
DEC = json.load(open(W + '/decisions.json'))
for k, n, b, cd, n2, k2 in twins:
    hits = [i for i, c in CAND.items() if mkey(f"{c['host']}/{c['handle']}") == mkey(k) or mkey(c.get('key', '')) == mkey(k)]
    for i in hits:
        DEC[i]['ok'] = False; DEC[i]['why'] = f'same artwork as {n2} (already in the app; dup_art hash {b}, colour {cd:.1f})'
    print(f'  TWIN pulled: {n} = {n2} (hash {b}, colour {cd:.1f}) ids {hits}')
    if not hits: sys.exit(f'DUPART STOPPED: twin {k} has no candidate row to pull')
json.dump(DEC, open(W + '/decisions.json', 'w'), indent=1)
print('DUPART: decisions.json updated; REBUILD (build.py) and gate again'); sys.exit(3)
