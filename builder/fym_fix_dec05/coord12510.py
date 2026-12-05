"""FYM 1.25.10: Sweet Jojo coordinated mats first for their own tile set (same-named collection on the store), WITHOUT re-running
v92_coordinated over every set (that moved Bespoke side-B mats away from their side A: gate [78]).
Writes the pairs into config/fym-coordinated.json (gate [57] reads it). Usage: coord12510.py <build_dir>"""
import sys, os, json, re
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
P = sys.argv[1] + '/index.html'; h = open(P).read(); i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
M, order = D['mats'], D['order']; idx = {k: n for n, k in enumerate(order)}
sj = [(k, o['n']) for k, o in M.items() if o.get('bn') == 'Sweet Jojo Mahjong' and not o.get('hid') and k.startswith('sweetjojomahjong.com/')]
pairs = {}
for s in D['sets']:
    if s.get('maker') != 'Sweet Jojo Mahjong': continue
    base = s['name'].replace(' (Melamine)', '')
    want = [k for k, n in sj if n == base] + sorted(k for k, n in sj if n.startswith(base + ' ·') or n == base + ' (with rules)')
    if not want: continue
    pairs[s['slug']] = want
    for f in ('cr', 'rank'):
        if f in s:
            w = [idx[k] for k in want]; s[f] = w + [x for x in s[f] if x not in w]
    print(s['name'], '->', [M[k]['n'] for k in want])
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]; open(P, 'w').write(h)
cp = REPO + 'config/fym-coordinated.json'; c = json.load(open(cp)); txt = open(cp).read().rstrip()
for k in list(c):
    if k.startswith('sweet-jojo-'): c.pop(k)
c.update(pairs)
for k in pairs: c['_src'][k] = 'Sweet Jojo: tiles + mat(s) are one same-named collection on the store (Dec 5 2026)'
json.dump(c, open(cp, 'w'), indent=1, ensure_ascii=False); print('pairs', len(pairs))
