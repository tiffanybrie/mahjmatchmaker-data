#!/usr/bin/env python3
"""THE APP AND THE ALBUM MUST AGREE (Tiffany Dec 28 2026 2:17pm, Miss Darling Tortoise: Find Your Mat-ch showed Toile de los Muertos first,
the album had never looked at it; 34 of the app's top 40 mats were never considered, because pull.py ignores greys and creams and is a
separate search). Every mat in the live app's first N (default 60) for this set must be in the album, or in Left out WITH a reason.
Album rule the same day (2:21pm): best match wins wherever it comes from: partners first, then Etsy, Amazon, the wider web. A brand not
being a partner (Mahjong Row & Co.) is never a reason to leave a mat out of an album.
usage: album_fym_top.py <album key> [N]   prints the missing ones with their photo names; exit 1 = look at them first."""
import json, re, sys, os
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
sys.path.insert(0, R + 'scripts/fym/auto'); from common import *
KEY = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
rec = json.load(open(R + f'config/album-records/{KEY}.json')); slug = rec['fym_slug']
os.makedirs('/tmp/fymtop', exist_ok=True); LJ = getjson(RAW_LIVE); p = f"/tmp/fymtop/{LJ['version']}.html"
if not os.path.exists(p): open(p, 'w').write(get(LJ['index'], 120))
h, _, _, D = load(p); cfg, _, _ = cfg_span(h); rk = json.loads(get(cfg['rkb'][0] + cfg['rk'], 120))
n = [i for i, s in enumerate(D['sets']) if s['slug'] == slug]
if not n: sys.exit(f'{KEY}: {slug} is not in the live app yet')
S = D['sets'][n[0]]; top = [x[0] for x in S['m']] + [D['order'][j] for j in (rk['cr'][n[0]] or rk['rank'][n[0]])]
seen = []; [seen.append(k) for k in top if k not in seen and not D['mats'].get(k, {}).get('hid')]
nn = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'(?i)mahjong|\bmat\b|neoprene|leatherette|ready to ship', '', s).lower())
spec = json.load(open(R + rec['spec']))['mats']; lo = json.load(open(R + rec['leftout']['file']))[rec['leftout']['key']]
have = {m.get('fym') for m in spec} | {(nn(m['name']), nn(m['brand'])) for m in spec}
out = {x.get('fym'): x for x in lo}; out.update({(nn(x['name']), nn(x['brand'])): x for x in lo})
miss = []
for r, k in enumerate(seen[:N], 1):
    m = D['mats'][k]; q = (nn(m['n']), nn(m['bn']))
    if k in have or q in have: continue
    x = out.get(k) or out.get(q)
    if x and (x.get('why_out') or x.get('why') or x.get('reason')): continue
    miss.append(f"#{r} {m['bn']} | {m['n']} | {m['f']}" + (' (sold out)' if m.get('oos') else ''))
print(f"ALBUM vs APP {KEY}: live app {LJ['version']}, first {N}: {N - len(miss)} in the album or left out with a reason, {len(miss)} never looked at")
for x in miss: print('  ', x)
sys.exit(bool(miss))
