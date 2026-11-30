"""Rebase the 1.24.5 build (Find Your Mat-ch thread, built on 1.24.4) onto the main chat's 1.24.7 -> 1.24.8 (Nov 30 2026).
Main chat shipped 1.24.5-1.24.7 while this was built: UI changes (match-card format, Table view picks), D.tiles Juniper/Dandy piles,
D.tv.backs Charleston walls. This takes 1.24.7's page and lays our changes on top: our D with every field the main chat changed
(1.24.4 -> 1.24.7) taken from 1.24.7, plus our three script lines (mc chunks 291-292, BACKG Holiday/Green/Pink adds) and the thumbs script.
Refuses on any field both sides changed differently. Usage: python3 rebase1248.py <base_1244.html> <ours_1245.html> <main_1247.html> <out.html>"""
import re, json, sys
def parts(p):
    h = open(p).read(); m = re.search(r'const D=(\{.*?\});\n', h, re.S); return h[:m.start()], json.loads(m.group(1)), h[m.end():]
aP, aD, aS = parts(sys.argv[1]); bP, bD, bS = parts(sys.argv[2]); cP, cD, cS = parts(sys.argv[3])
conf = []; took = 0
def merge(a, b, c, path, depth):
    global took
    if a == c: return b
    if a == b: took += 1; return c
    if depth == 0 or not all(isinstance(x, dict) for x in (a, b, c)):
        if b != c: conf.append(path)
        return c
    out = dict(b)
    for k in set(a) | set(c):
        if a.get(k) != c.get(k):
            v = merge(a.get(k), b.get(k), c.get(k), path + [k], depth - 1)
            if v is None: out.pop(k, None)
            else: out[k] = v
    return out
D = merge(aD, bD, cD, [], 3)
if conf: sys.exit(f'REFUSE: both sides changed {conf}')
# pre-D: one insertion of ours (thumbs script) on a line the main chat also grew at the same spot
aL, bL, cL = aP.split('\n'), bP.split('\n'), cP.split('\n')
for i in range(len(aL)):
    if aL[i] == bL[i]: continue
    x, y = aL[i], bL[i]; p = 0
    while x[p] == y[p]: p += 1
    s = 0
    while s < len(x) - p and x[-1 - s] == y[-1 - s]: s += 1
    ins = y[p:len(y) - s]; assert x[p:len(x) - s] == '', 'ours is not a pure insertion'
    assert cL[i][:p] == x[:p], 'main line differs before our insertion'
    cL[i] = cL[i][:p] + ins + cL[i][p:]
aL, bL, cL2 = aS.split('\n'), bS.split('\n'), cS.split('\n')
for i in range(len(aL)):
    if aL[i] != bL[i]:
        assert cL2[i] == aL[i], f'post-D line {i} changed on both sides'
        cL2[i] = bL[i]
out = '\n'.join(cL) + 'const D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n' + '\n'.join(cL2)
out = out.replace('Find Your Mat-ch 1.24.7</small>', 'Find Your Mat-ch 1.24.8</small>')
assert 'Find Your Mat-ch 1.24.8</small>' in out
open(sys.argv[4], 'w').write(out)
print('1.24.8 written; fields taken from 1.24.7:', took)
