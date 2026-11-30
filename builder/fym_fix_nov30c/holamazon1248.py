"""FYM 1.24.8 gate [74] fix (Nov 30): on a NEW Holiday tile set (add 'nov30-v1245', e.g. Let's Mahj On Let's Be Merry!), no Amazon
(ShopMy) mat may sit in the first 6 non-pick places of the colour deck (s.cr) while a partner holiday mat matches (top 30).
Moves those Amazon mats to just after the 6th non-pick place; every other position keeps its order. Usage: python3 holamazon1248.py <build_dir>"""
import sys, re, json
p = sys.argv[1] + '/index.html'; h = open(p).read()
m = re.search(r'const D=(\{.*?\});\n', h, re.S); D = json.loads(m.group(1))
hol = set(json.loads(re.search(r'BACKG=(\{.*?\});', h).group(1)).get('Holiday', []))
O, M, T = D['order'], D['mats'], D['tiles']; n = 0
for s in D['sets']:
    if s['name'] not in hol or 'cr' not in s or (T.get(s['tile']) or {}).get('add') != 'nov30-v1245': continue
    pk = {e[0] if isinstance(e, list) else e for e in (s.get('m') or [])}
    vis = [j for j in s['cr'] if not M[O[j]].get('hid')]
    if not any(M[O[j]].get('pa') and M[O[j]].get('hol') for j in vis[:30]): continue
    top = [j for j in vis if O[j] not in pk][:6]
    am = [j for j in top if M[O[j]].get('b') == 'Amazon']
    if not am: continue
    rest = [j for j in s['cr'] if j not in am]; anchor = top[-1] if top[-1] not in am else [j for j in top if j not in am][-1]
    # place after the 6th non-pick non-Amazon mat
    nonam = [j for j in rest if not M[O[j]].get('hid') and O[j] not in pk]
    after = nonam[min(5, len(nonam) - 1)]; i = rest.index(after) + 1
    s['cr'] = rest[:i] + am + rest[i:]; n += len(am)
    print(s['name'], 'moved', [M[O[j]]['n'] for j in am])
h = h[:m.start(1)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[m.end(1):]
open(p, 'w').write(h); print('moved', n)
