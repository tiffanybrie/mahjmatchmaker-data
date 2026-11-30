"""FYM 1.24.5 stock refresh prep (Nov 30 2026). The store read ran in the cloud browser (tools/probe.html #stock on every visible
item's Shopify /products/<handle>.js, variant first) and only the DIFFERENCES from the live 1.24.3 flags were kept, in
builder/fym_fix_nov30c/store-read-nov30.json: [jobIndex, result, itemKey, brand, name, flags, variant]; result = 'a:priceCents[:P]'
(a = available, P = the store's title/handle says pre-order / arriving / coming soon), 'V1:cents' (the app's variant id is gone,
product available), 'E404' (product page gone), 'Ex' (store refused the read: rate limit). Every item NOT in that file read the
same as its live flag. This writes answers in builder/fym_fix_nov17/stock120.py format so the usual rules apply (unknown keeps
its flag, pre-order counts as in stock), plus two by-eye fixes found in the read:
  - Sunday Mahjong renamed 3 tile-set listings (old preorder handles 404): Hummingbird, December 1994, Nature Walk -> repointed
    to the new pages, which read sold out.
  - Oh My Mahjong dropped Jasmine + Pearlescent tile sets from its site (OMM removes sold-out pieces): read as sold out.
Usage: python3 stockprep1245.py <build dir>   (repoints in the build, writes stock-answers-nov30.json next to this file)"""
import sys, os, json, re, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); B = sys.argv[1]; P = B + '/index.html'
h = open(P).read(); i = h.index('const D=') + 8; D, e = json.JSONDecoder().raw_decode(h[i:]); e += i
DM = {x[2]: x for x in json.load(open(HERE + '/store-read-nov30.json'))}
def target(u):
    if not u or re.search(r'shopmy|etsy\.com|amazon\.|amzn\.', u, re.I): return None
    q0 = urllib.parse.urlparse(u); q = urllib.parse.parse_qs(q0.query); path = q0.path
    if 'redirect' in q: r = urllib.parse.urlparse(q['redirect'][0]); path = r.path; q = urllib.parse.parse_qs(r.query)
    m = re.search(r'/products/([^/?#]+)', path)
    return (q0.netloc, m.group(1), (q.get('variant') or [None])[0]) if m else None
RENAME = {'sundaymahjong.com/hummingbird-tile-set-1': ('hummingbird-tile-set-preorder-est-jan-feb-27', 'hummingbird-mahjong-tile-set'),
          'sundaymahjong.com/december-1994-tile-set-preorder-est-nov-27': ('december-1994-tile-set-preorder-est-nov-27', 'december-1994-mahjong-tile-set'),
          'sundaymahjong.com/nature-walk-tile-set-preorder-est-oct-26': ('nature-walk-tile-set-preorder-est-oct-26', 'nature-walk-mahjong-tile-set')}
GONE_SOLD = {'t:www.ohmymahjong.com/jasmine-tile-set', 't:www.ohmymahjong.com/pearlescent-tile-set'}
n_rep = 0
for k, (old, new) in RENAME.items():
    o = D['tiles'][k]
    for f in ('u', 'u0', 'u_plain'):
        if o.get(f) and old in o[f]: o[f] = o[f].replace(old, new); n_rep += 1
A = {}
def put(t, a, pc=None, pre=False):
    j = A.setdefault(f'{t[0]}|{t[1]}', {})
    if t[2]: j.setdefault('v', []).append([t[2], a, pc])
    else: j['a'] = a; j['p'] = pc
    if pre: j['t'] = 'pre-order'
vis = {s['tile'] for s in D['sets']}; prelaunch = []
for kind, coll in (('m', D['mats']), ('r', D['racks']), ('t', D['tiles'])):
    for k, o in coll.items():
        if (kind != 't' and o.get('hid')) or (kind == 't' and k not in vis): continue
        key = f'{kind}:{k}'; t = target(o.get('u') or o.get('u0') or '')
        if not t: continue
        x = DM.get(key); r = x[1] if x else None
        if key in GONE_SOLD: put(t, 0); continue
        if k in RENAME: put(t, 0); continue
        if r is None: put(t, 0 if o.get('oos') else 1); continue
        if r in ('E404', 'Ex'): A[f'{t[0]}|{t[1]}'] = {'e': 'product page gone (404) Nov 30' if r == 'E404' else 'store refused the read (rate limit) Nov 30'}; continue
        p_ = r.split(':'); pc = int(p_[1]) if p_[1].isdigit() else None; pre = r.endswith(':P')
        if p_[0] == 'V1': put((t[0], t[1], None), 1, pc); continue
        put(t, int(p_[0]), pc, pre)
        if o.get('pre') and p_[0] == '1' and not pre: o.pop('pre'); prelaunch.append((o.get('bn') or o.get('b'), o.get('n')))
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[e:]; open(P, 'w').write(h)
json.dump(A, open(HERE + '/stock-answers-nov30.json', 'w'), indent=0)
print('repointed fields', n_rep, '| answers', len(A), '| launched (pre flag cleared):', prelaunch)
