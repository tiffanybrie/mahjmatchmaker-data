#!/usr/bin/env python3
"""FYM fast-load build (Dec 7 2026, docs/fym/LOAD-TIME-PLAN-dec07.md STEP 1: loader change only, no data change).

  python3 builder/fym_fastload.py build  --src <old-form index.html> --site-app <dir holding fym-v72 + thumbs dirs> --out <dir> --bases <url>[,<url>] [--chunk-kb 300] [--prio keylog.json] [--first N]
  python3 builder/fym_fastload.py rehydrate <fast build dir> <out dir>      # old-form copy of a fast build (D with rank + photos), for the old gate checks / tools
  python3 builder/fym_fastload.py selftest <fast build dir> --src <old-form index.html> --site-app <dir>   # proves nothing was lost

What changes (and nothing else):
  * the 46 blocking <script src> bundles (b*.js, thumbs*.js), the __LAZY loader and the inline IMG blocks leave the page; their 4,396 photos
    (60 MB) are repacked into small JSON chunks  c/NNN.json  {key: data URI}, in the order the first decks need them;
  * every other photo typed into the page (D.tv.mo / ro / backs, MC, BLOGO, TVD ...) becomes a placeholder URI that resolves to a chunk key;
  * D.sets[i].rank / .cr (1.6 MB compressed, only read once a set or mat is picked) move to c/rk.json and load right after first paint;
  * fym_fastload_rt.js is inlined first: window.IMG lookup + placeholders + swap-in + idle prefetch (see that file).
"""
import sys, os, re, json, gzip, hashlib, base64, io, argparse, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
JD = re.compile(r'https://cdn\.jsdelivr\.net/gh/tiffanybrie/mahjmatchmaker-data@[0-9a-f]{40}/site-app/(fym-[^/]+)/([^"]+)')
PFX_IMG = 'window.IMG=Object.assign(window.IMG||{},'
DATA = re.compile(r'data:image/(?:webp|png|jpeg|jpg|gif);base64,[A-Za-z0-9+/=]+')
KEYOK = re.compile(r'^[A-Za-z0-9_.-]+$')
dec = json.JSONDecoder()


def parse_img_blocks(txt):
    out, i = [], 0
    while True:
        j = txt.find(PFX_IMG, i)
        if j < 0: break
        o, e = dec.raw_decode(txt, j + len(PFX_IMG)); out.append(o); i = e
    return out


def local(site_app, src):
    m = JD.match(src)
    return os.path.join(site_app, m.group(1), m.group(2)) if m else os.path.join(site_app, 'fym-v72', src)


def d_span(h):
    i = h.find('const D=') + 8
    _, end = dec.raw_decode(h, i)
    return i, end


def replay(html, site_app):
    """final key -> data URI, replaying the page's own load order (blocking scripts, inline blocks, app inline IMG[...]=, then the __LAZY bundles)."""
    final, src_of = {}, {}
    lazy = json.loads(re.search(r'window\.__LAZY=(\[[^\]]*\])', html).group(1)) if 'window.__LAZY=' in html else []
    def put(o, lab):
        for k, v in o.items(): final[k] = v; src_of[k] = lab
    for m in re.finditer(r'<script([^>]*)>(.*?)</script>', html, re.S):
        a, b = m.group(1), m.group(2)
        ms = re.search(r'src="([^"]+)"', a)
        if ms:
            for o in parse_img_blocks(open(local(site_app, ms.group(1)), encoding='utf-8').read()): put(o, ms.group(1))
        else:
            for o in parse_img_blocks(b): put(o, 'inline')
            for mm in re.finditer(r'IMG\[(["\'])([^"\']+)\1\]="(data:image/[^"]+)"', b): put({mm.group(2): mm.group(3)}, 'app')
    for f in lazy:
        for o in parse_img_blocks(open(local(site_app, f), encoding='utf-8').read()): put(o, 'LAZY:' + f)
    return final


def dims(uri):
    try:
        im = Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1])))
        w, h = im.size
        a = 1 if (im.mode in ('RGBA', 'LA', 'PA') or 'transparency' in im.info) else 0
        return w, h, a
    except Exception:
        return 4, 3, 0


def build(a):
    html = open(a.src, encoding='utf-8').read()
    final = replay(html, a.site_app)
    print('photos in the old page:', len(final), round(sum(map(len, final.values())) / 1e6, 1), 'MB')
    head_end = html.find('</head>')
    # 1. strip the old loaders / blocks; collect extras
    body = html
    body = re.sub(r'<script>window\.IMG=window\.IMG\|\|\{\};window\.__LAZY=\[[^\]]*\];</script>\n?', '', body, count=1)
    body = re.sub(r'<script src="[^"]+"></script>\s*', '', body)
    body = re.sub(r'<script>window\.IMG=Object\.assign\(window\.IMG\|\|\{\},\{.*?\}\);?\s*</script>\s*', '', body, flags=re.S)
    assert 'window.__LAZY=' not in body and '<script src=' not in body, 'old loaders still present'
    body = re.sub(r';?IMG\[(["\'])[^"\']+\1\]="data:image/[^"]+";', ';', body)
    # old end-of-page lazy loader -> nothing (the runtime sets __imgsReady itself)
    pat = re.compile(r'\(function\(\)\{const L=window\.__LAZY\|\|\[\];.*?requestAnimationFrame\(\(\)=>setTimeout\(go,0\)\);\}\)\(\);', re.S)
    assert pat.search(body), 'end lazy loader not found'
    body = pat.sub('', body, count=1)
    # 2. D: rank / cr to the sidecar
    i, e = d_span(body)
    D = dec.raw_decode(body, i)[0]
    rk = {'rank': [s.pop('rank', []) for s in D['sets']], 'cr': [s.pop('cr', []) for s in D['sets']]}
    Dtxt = json.dumps(D, separators=(',', ':'), ensure_ascii=False)
    body = body[:i] + Dtxt + body[e:]
    # 3. every remaining photo typed into the page -> placeholder (head logos stay: first paint)
    hb = body.find('</head>')
    by_val = {}
    for k, v in final.items(): by_val.setdefault(v, k)
    extras = {}
    def rep(m):
        v = m.group(0)
        if len(v) < 3000: return v
        k = by_val.get(v)
        if not k:
            k = 'x' + hashlib.md5(v.encode()).hexdigest()[:12]; by_val[v] = k; extras[k] = v
        return '\x00TOK:' + k + '\x00'
    head, rest = body[:hb], body[hb:]
    rest = DATA.sub(rep, rest)
    allv = dict(final); allv.update(extras)
    for k in allv: assert KEYOK.match(k), 'odd photo key ' + k
    # 4. priority order -> chunks
    Dn = json.loads(Dtxt)
    prio = []
    def add(k):
        if k in allv and k not in seen: seen.add(k); prio.append(k)
    seen = set()
    if a.prio and os.path.exists(a.prio):
        for k in json.load(open(a.prio)): add(k)
    for k in ('seal', 'wmn'): add(k)
    for v in Dn['logos'].values(): add(v)
    T, M, R = Dn['tiles'], Dn['mats'], Dn['racks']
    for s in Dn['sets']:
        t = T.get(s['tile']); 
        if t and not t.get('hid') and not s.get('hid'): add(t.get('pile'))
    for mid in Dn['order']:
        o = M.get(mid)
        if o and not o.get('hid'): add(o.get('th'))
    for rid, o in R.items():
        if not o.get('hid'): add(o.get('im'))
    for t in T.values(): add(t.get('pile'))
    for o in M.values(): add(o.get('th'))
    for o in R.values(): add(o.get('im'))
    for k in sorted(allv): add(k)
    cap = a.chunk_kb * 1000
    chunks, cur, sz = [], {}, 0
    for k in prio:
        n = len(allv[k]) + len(k) + 8
        if cur and sz + n > cap: chunks.append(cur); cur, sz = {}, 0
        cur[k] = allv[k]; sz += n
    if cur: chunks.append(cur)
    idxm = {}
    for ci, c in enumerate(chunks):
        for k, v in c.items():
            w, h, al = dims(v); idxm[k] = [ci, w, h, al]
    os.makedirs(os.path.join(a.out, 'c'), exist_ok=True)
    for f in os.listdir(os.path.join(a.out, 'c')): os.remove(os.path.join(a.out, 'c', f))
    names = []
    for ci, c in enumerate(chunks):
        nm = '%03d.json' % ci; names.append(nm)
        open(os.path.join(a.out, 'c', nm), 'w').write(json.dumps(c, separators=(',', ':')))
    open(os.path.join(a.out, 'c', 'rk.json'), 'w').write(json.dumps(rk, separators=(',', ':')))
    # which chunks does the first screen + first decks use? (the ones holding the first N priority keys)
    firstn = a.first
    first = sorted({idxm[k][0] for k in prio[:firstn]})
    cfg = {'v': 1, 'bases': [b if b.endswith('/') else b + '/' for b in a.bases.split(',')], 'rk': 'rk.json', 'cn': names, 'idx': idxm, 'first': first,
           'order': list(range(len(chunks))), 'idleAfter': 1200}
    rt = open(os.path.join(HERE, 'fym_fastload_rt.js'), encoding='utf-8').read().replace('__FYMCFG__', json.dumps(cfg, separators=(',', ':')))
    # 5. tokens (need dims) + runtime + sets()
    PF = 'data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20data-fym=%27'
    def tokstr(k):
        _, w, h, al = idxm[k]
        return PF + k + '%27%20width=%27' + str(w) + '%27%20height=%27' + str(h) + '%27%20viewBox=%270%200%20' + str(w) + '%20' + str(h) + '%27%3E' + ('' if al else '%3Crect%20width=%27' + str(w) + '%27%20height=%27' + str(h) + '%27%20fill=%27%23f3e6dc%27/%3E') + '%3C/svg%3E'
    rest = re.sub(r'\x00TOK:([^\x00]+)\x00', lambda m: tokstr(m.group(1)), rest)
    out = head + rest
    # runtime goes right before the first <script> of the body (where the old loaders were)
    j = out.find('<script', out.find('</head>'))
    out = out[:j] + '<script>/*FYMLAZY*/' + rt + '</script>\n' + out[j:]
    # D getters right after the data literal
    i2, e2 = d_span(out)
    out = out[:e2] + ';FYMLAZY.sets(D)' + out[e2:]
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, 'index.html'), 'w', encoding='utf-8').write(out)
    tot = sum(os.path.getsize(os.path.join(a.out, 'c', n)) for n in names)
    print('index.html', round(len(out.encode()) / 1e6, 2), 'MB; chunks', len(names), 'total', round(tot / 1e6, 1), 'MB; first chunks', first, '; extras', len(extras), '; rk.json', round(os.path.getsize(os.path.join(a.out, 'c', 'rk.json')) / 1e6, 2), 'MB')
    json.dump({'prio_head': prio[:60]}, open(os.path.join(a.out, 'c', '_manifest.json'), 'w'))


def parse_fast(h):
    m = re.search(r'/\*FYMLAZY\*/.*?var W=window,CFG=(\{.*?\});\n', h, re.S)
    cfg = dec.raw_decode(h[h.index('CFG=') + 4:])[0]
    return cfg


def rehydrate(fast_dir, out_dir):
    h = open(os.path.join(fast_dir, 'index.html'), encoding='utf-8').read()
    import fym_dsplit; h = fym_dsplit.full_html(h, fast_dir)   # split step 2: catalog back inline first
    cfg = parse_fast(h)
    allv = {}
    for nm in cfg['cn']: allv.update(json.load(open(os.path.join(fast_dir, 'c', nm[1] if isinstance(nm, list) else nm))))
    rk = json.load(open(os.path.join(fast_dir, 'c', cfg['rk'])))
    PF = 'data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20data-fym=%27'
    tokre = re.compile(re.escape(PF) + r"([A-Za-z0-9_.-]+)%27[^\"'\\]*?%3C/svg%3E")
    i, e = d_span(h)
    D = dec.raw_decode(h, i)[0]
    for ix, s in enumerate(D['sets']): s['rank'] = rk['rank'][ix]; s['cr'] = rk['cr'][ix]
    Dtxt = json.dumps(D, separators=(',', ':'), ensure_ascii=False)
    Dtxt = tokre.sub(lambda m: allv[m.group(1)], Dtxt)
    out = h[:i] + Dtxt + h[e:].replace(';FYMLAZY.sets(D)', '', 1)
    # app code: tokens back to photos too
    out = out[:i + len(Dtxt)] + tokre.sub(lambda m: allv[m.group(1)], out[i + len(Dtxt):])
    # rack photos as one inline IMG block (what builder/fym_rack_images.py scans for)
    racks = {o['im']: allv[o['im']] for o in D['racks'].values() if o.get('im') in allv}
    a_ = out.find('<script>/*FYMLAZY*/'); out = out[:a_] + out[out.index('</script>', a_) + 10:]   # the old form has no lazy runtime
    j = a_
    # every photo the old page held in window.IMG, as the old thumbs bundle (an external script file next to the page). The website copy's
    # <base href> points at the CDN, so it is dropped in this local old-form copy (the symlinked v72 files resolve locally instead).
    open(os.path.join(out_dir, 'thumbs_rehydrated.js'), 'w', encoding='utf-8').write('window.IMG=Object.assign(window.IMG||{},' + json.dumps(allv, separators=(',', ':')) + ');window.__imgsReady=true;')
    out = out[:j] + '<script>window.IMG=Object.assign(window.IMG||{},' + json.dumps(racks, separators=(',', ':')) + ');</script>\n<script src="thumbs_rehydrated.js"></script>\n' + out[j:]
    out = re.sub(r'<base href="[^"]*">', '', out, count=1)
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8').write(out)
    return out


def selftest(a):
    fast = a.dir
    h = open(os.path.join(fast, 'index.html'), encoding='utf-8').read()
    cfg = parse_fast(h)
    old = open(a.src, encoding='utf-8').read()
    final = replay(old, a.site_app)
    allv = {}
    for nm in cfg['cn']: allv.update(json.load(open(os.path.join(fast, 'c', nm[1] if isinstance(nm, list) else nm))))
    bad = [k for k, v in final.items() if allv.get(k) != v]
    print('photos checked:', len(final), 'lost or changed:', len(bad), bad[:5])
    import tempfile
    t = tempfile.mkdtemp(); rh = rehydrate(fast, t)
    oi, oe = d_span(old); ri, re_ = d_span(rh)
    Dold = dec.raw_decode(old, oi)[0]; Dnew = dec.raw_decode(rh, ri)[0]
    print('D identical after rehydrate:', Dold == Dnew)
    ok = not bad and Dold == Dnew
    # every placeholder in the fast index resolves to a stored photo
    PF = 'data:image/svg+xml,%3Csvg%20xmlns=%27http://www.w3.org/2000/svg%27%20data-fym=%27'
    keys = set(re.findall(re.escape(PF) + r'([A-Za-z0-9_.-]+)%27', h))
    miss = [k for k in keys if k not in allv]
    print('placeholders in page:', len(keys), 'unresolved:', len(miss)); ok = ok and not miss
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    b = sp.add_parser('build'); b.add_argument('--src', required=True); b.add_argument('--site-app', required=True); b.add_argument('--out', required=True)
    b.add_argument('--bases', required=True); b.add_argument('--chunk-kb', type=int, default=300); b.add_argument('--prio', default=''); b.add_argument('--first', type=int, default=40)
    r = sp.add_parser('rehydrate'); r.add_argument('dir'); r.add_argument('out')
    s = sp.add_parser('selftest'); s.add_argument('dir'); s.add_argument('--src', required=True); s.add_argument('--site-app', required=True)
    a = ap.parse_args()
    if a.cmd == 'build': build(a)
    elif a.cmd == 'rehydrate': rehydrate(a.dir, a.out)
    elif a.cmd == 'selftest': selftest(a)
    else: ap.print_help()
