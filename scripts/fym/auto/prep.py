#!/usr/bin/env python3
"""FYM auto release, step 1 of 4: PREP (scripts/fym/auto/RUNBOOK.md).
  - workspace: the live build (site-app/live.json on fym-site-preview) -> $FYM_AUTO_WORK/build/index.html + c/rk.json
  - stock: every visible mat / rack / tile set read from its own store (scripts/fym_stock_check.py) -> stock.json
  - discover: every partner Shopify store's catalogue diffed against the live build, plus the open rows of
    config/new-products-ledger.json and config/fym-pending-queue.json -> candidates.json (with the hold reason for anything held)
  - photos: up to 5 store photos per candidate -> img/<id>/, contact sheets sheets/NN.jpg for the photo check
Usage: python3 scripts/fym/auto/prep.py [--since YYYY-MM-DD] [--no-stock]
Prints one summary line; exit 2 = could not even start (live build unreadable)."""
import os, re, sys, json, io, time, shutil, subprocess, collections, urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from PIL import Image, ImageDraw, ImageFont

W = WORK; B = os.path.join(W, 'build'); os.makedirs(B + '/c', exist_ok=True)
ST = state()
# ---------- 1. workspace
try:
    LJ = getjson(RAW_LIVE)
    h = get(LJ['index'], 120)
    open(B + '/index-live.html', 'w', encoding='utf-8').write(h)   # Dec 27: the page exactly as served; gate.sh measures live on this (gate [179] budgets)
    # FYM split step 2 (Dec 19): the live page keeps its catalog in c/d/ files; the workspace copy is the full (step-1) page
    sys.path.insert(0, REPO + 'builder'); import fym_dsplit; h = fym_dsplit.full_html(h)
    open(B + '/index.html', 'w', encoding='utf-8').write(h)
except Exception as e:
    print('PREP FAILED: live build unreadable:', e); sys.exit(2)
cfg, _, _ = cfg_span(h)
open(B + '/c/rk.json', 'w').write(get(cfg['rkb'][0] + cfg['rk'], 120))
_, _, _, D = load(B + '/index.html')
LIVEV = version(h); assert LIVEV == LJ['version'], (LIVEV, LJ['version'])
ST.update(live=LJ['version'], live_index=LJ['index'], prepared=now().isoformat(timespec='seconds'))
# ---------- 2. stock
if '--no-stock' not in sys.argv:
    r = subprocess.run([sys.executable, REPO + 'scripts/fym_stock_check.py', B, '--out', W + '/stock.json'], capture_output=True, text=True, timeout=3600)
    ST['stock_log'] = (r.stdout + r.stderr)[-1500:]
    if r.returncode: print('stock check failed:', r.stderr[-800:])
# ---------- 3. discover
ct = jload(REPO + 'config/code-truth.json')
nrm = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower().replace('&', 'and'))
PARTNERS = {nrm(k) for k in ct['pct']} | {nrm(k) for k, v in (ct.get('terms') or {}).items() if isinstance(v, dict) and v.get('code')}; REMOVED = {nrm(k) for k in (ct.get('removed_brands') or {})}
TERMS = {nrm(k): v for k, v in (ct.get('terms') or {}).items() if isinstance(v, dict)}
def is_partner(b):
    k = nrm(b)
    return k not in REMOVED and (b in ALLOWED or any(p and (p == k or p.startswith(k) or k.startswith(p)) for p in PARTNERS))
def code_ok(b):
    k = nrm(b); t = next((v for kk, v in TERMS.items() if kk and (kk == k or kk.startswith(k) or k.startswith(kk))), {})
    return 'coming soon' not in str(t.get('status', '')).lower()
# existing keys (visible AND hidden: a hidden product is never re-added) by (host w/o www, handle)
HAVE = set()
for coll in ('mats', 'racks', 'tiles'):
    for k, o in D[coll].items():
        base = k.split('#')[0]
        if '/' in base: hh, hd = base.split('/', 1); HAVE.add((nohost(hh), hd.lower()))
        for u in (o.get('u'), o.get('u0'), o.get('u_store'), o.get('u_plain')):
            t = handle_of(u)
            if t: HAVE.add((nohost(t[0]), t[1]))
# one template per store host: brand name, discount link pattern, code page, partner flags (from an existing visible item)
TPL = {}
ALLOWED = {b for b, why in jload(REPO + 'builder/fym_flags/nonpartner_allow.json')['brands'].items() if re.search(r'whole line|allowed', str(why), re.I) and not re.search(r'not allowed|removed|parked', str(why), re.I)}
for coll in ('mats', 'tiles', 'racks'):
    for k, o in D[coll].items():
        if o.get('hid') or o.get('rt') or not o.get('u') or not (o.get('pa') or o.get('bn') in ALLOWED): continue
        t = handle_of(o.get('u0') or o['u']) or handle_of(o['u'])
        if not t: continue
        hh = nohost(t[0]); TPL.setdefault(hh, dict(bn=o['bn'], b=o.get('b', o['bn']), u=o['u'], u0=o.get('u0') or '', handle=t[1], dc=o.get('dc', ''), pa=o['pa'], nc=o.get('nc', False), host=t[0], ncn=o.get('ncn')))
# Dec 31: a partner with no product in the app yet has no template above, so its store was never scanned (Bloomjong).
sys.path.insert(0, REPO + 'scripts/fym/auto'); from fym_seeds import seed_templates
for _hh, _t in seed_templates(REPO, set(TPL), tuple((ct.get('removed_brands') or {}))).items(): TPL[_hh] = _t; print('  new partner store seeded:', _t['bn'], _hh)
# ...and the gate's partner list (builder/fym_flags/nonpartner_allow.json 'partners') learns the brand the same run (1.25.57 gate [9]/[10]).
_NPA = jload(REPO + 'builder/fym_flags/nonpartner_allow.json')
_new = [t['bn'] for t in TPL.values() if t.get('seed') and t['bn'] not in _NPA['partners']]
if _new: _NPA['partners'] += _new; jsave(REPO + 'builder/fym_flags/nonpartner_allow.json', _NPA); print('  gate partner list +', _new)
RULES = jload(REPO + 'scripts/fym/auto/rules.json')
SKIP = re.compile(RULES['skip_regex'], re.I)
CARRY = jload(REPO + 'config/fym-auto-carry.json', {}) or {}
DUPES = jload(REPO + 'config/fym-auto-dupes.json', {}) or {}   # QA-found same-design duplicates (build.py)
since = sys.argv[sys.argv.index('--since') + 1] if '--since' in sys.argv else ST.get('next_since') or RULES['first_since']
def kind_of(title, ptype, tags):
    t = (title + ' | ' + (ptype or '')).lower()
    if SKIP.search(t): return None
    pt = (ptype or '').lower()
    # Dec 23: a mat under 25 inches is a mini (her rule: no mini products); the size sits in the title as 20″ / 20" / 20-inch.
    # Mats only: racks are 18-24 inches long and must not be caught by a size.
    _mini = re.search(r'\b(?:1\d|2[0-4])(?:\.\d+)?\s*(?:″|"|”|-?\s?inch|in\b)', title, re.I)
    if _mini and (re.search(r'\bmats?\b', pt) or re.search(r'\bmats?\b', t)) and not re.search(r'tile', pt): return None
    if re.search(r'\bmats?\b', pt) and not re.search(r'tile', pt): return 'mat'
    if re.search(r'\bracks?\b', pt): return 'rack'
    if re.search(r'\btiles?\b|tile set', pt) and not re.search(r'\bmat', pt): return 'tiles'
    if re.search(r'\bracks?\b|pusher', t): return 'rack'
    if re.search(r'\bmats?\b', t) and not re.search(r'tile set|tiles\b', title.lower()): return 'mat'
    if re.search(r'\btiles?\b|tile set|mahjong set|mahj set', t): return 'tiles'
    return None
def products(hostname):
    out = []
    for pg in range(1, 30):
        try: j = getjson(f'https://{hostname}/products.json?limit=250&page={pg}', 60)
        except Exception as e:
            return out, f'{type(e).__name__}: {str(e)[:80]}'
        ps = j.get('products', [])
        out += ps
        if len(ps) < 250: break
        time.sleep(.5)
    return out, None
CANDS, HELD, STORES = {}, [], {}
STOPW = r'\b(mahjong|mahj|mat|mats|tiles?|tile set|set|racks?|pushers?|with|the|and|of|in|leatherette|neoprene|sleek ?surface|vegan leather|american|engraved|collection|edition|pre-?order|in stock|coming soon)\b'
# Dec 18: the scheduled run's QA held 14 mats that were the same design as one already in the app under a longer store title
# ("Mahjong by SI(TM) X Mahjong Mat | 33" Neoprene | Ready to Ship" vs "X"; Splash square vs round of one design). Strip the brand
# prefix, everything after the first "|", sizes, shape and "ready to ship" before comparing.
# Jan 2 2027 (partner coverage): My Fair puts the COLOURWAY after "|" ("CRYSTAL CONFETTI | Sorbet Pink | ..."), so cutting there
# held every new colour as "already in the app". Their titles are compared whole.
PIPE_KEEPS_COLOUR = {'My Fair Mahjong'}
def nname(s, brand=None):
    s = (s or '').lower().replace('\u2122', '').replace('\u00ae', '')
    if brand not in PIPE_KEEPS_COLOUR: s = s.split('|')[0]
    s = re.sub(r'^\s*mahjong by si\b', '', s)
    s = re.sub(r'\d+(\.\d+)?\s*(\u2033|"|in\b|inch(es)?\b|\'\')', ' ', s)
    s = re.sub(r'\b(ready to ship|round|square|faux leather|large|small)\b', ' ', s)
    s = re.sub(r'\b(ohbon studios artist|artist collab|artist)\b', ' ', s)   # Jan 1 2027: Spools titles add the artist credit; LBB titles don't
    return re.sub(r'[^a-z0-9]', '', re.sub(STOPW, '', s))
NAMES = collections.defaultdict(dict)   # brand -> normalized name -> key (visible or hidden): renamed listings come back under a new handle
for coll in ('mats', 'racks', 'tiles'):
    for k, o in D[coll].items():
        if o.get('n'): NAMES[o.get('bn')][nname(o['n'], o.get('bn'))] = k
def add(c):
    cid = key_id(c['key']); c['id'] = cid
    if cid not in CANDS: CANDS[cid] = c
def card_rows(hh, tpl, p, why_forced=None):
    """one card per product; one per design variant when variants carry their own photos and a design option"""
    title = re.sub(r'\s+', ' ', p['title']).strip()
    k = kind_of(title, p.get('product_type'), p.get('tags'))
    if not k: return
    variants = p.get('variants') or []
    avail = any(v.get('available') for v in variants)
    prices = [float(v['price']) for v in variants if v.get('price')] or [0]
    imgs = [i['src'] for i in p.get('images') or []]
    held = []
    if not code_ok(tpl['bn']): held.append('code not confirmed yet (CODE FIRST rule)')
    if not is_partner(tpl['bn']) or tpl['bn'] in RULES.get('needs_yes', []): held.append('not a partner brand: needs her yes')
    big = RULES['big_brands'].get(tpl['bn'])
    if big and k == 'tiles' and big.get('tiles') is False: held.append('never: ' + tpl['bn'] + ' tile sets')
    if tpl['bn'] in RULES['mats_never'] and k == 'mat': held.append('never: ' + tpl['bn'] + ' mats (search-only brand, tiles and racks only)')
    if re.search(r'coming[ -]soon', title + ' ' + p['handle'], re.I) and not avail: held.append('not on sale yet (coming soon)')
    if not imgs: held.append('no product photo in the store')
    _nm = nname(title, tpl['bn'])
    dup = next((NAMES[bb].get(_nm) for bb in [tpl['bn']] + RULES.get('same_catalog', {}).get(tpl['bn'], []) if NAMES[bb].get(_nm)), None)
    if f"{hh}/{p['handle'].lower()}" in DUPES: held.append('already in the app (same design, ' + DUPES[f"{hh}/{p['handle'].lower()}"][:60] + ')')
    if dup and len(_nm) > 3: held.append('already in the app under another listing (' + dup + ')')
    # Jan 1 2027: Brewtifully labels its 2mm/3mm thickness option 'Color'; a 'colour' option whose values are all measurements is not a colour
    opt = next((o for o in p.get('options') or [] if re.search(r'colou?r|design|pattern|style|print|theme', o.get('name', ''), re.I)
                and not all(re.fullmatch(r'\s*[\d.]+\s*(mm|cm|in|inch|")?(\s*x\s*[\d.]+\s*(mm|cm|in|inch|")?)?\s*', str(vv), re.I) for vv in (o.get('values') or ['x']))), None)
    vimgs = {}
    if opt and len(variants) > 1:
        oi = (p['options'].index(opt) + 1)
        for v in variants:
            fi = (v.get('featured_image') or {}).get('src')
            nm = v.get(f'option{oi}')
            if fi and nm and nm not in vimgs: vimgs[nm] = (v, fi)
    rows = []
    if len(vimgs) >= 2:
        for nm, (v, fi) in vimgs.items():
            vs = [x for x in variants if x.get(f'option{p["options"].index(opt) + 1}') == nm]
            rows.append(dict(name=f"{title} · {nm}", vname=nm, variant=v['id'], imgs=[fi] + [i for i in imgs if i != fi][:3], avail=any(x.get('available') for x in vs),
                             price=min(float(x['price']) for x in vs if x.get('price')), key=f"{hh}/{p['handle']}--{slug(nm)}"))
    else:
        rows.append(dict(name=title, vname='', variant=None, imgs=imgs[:8], avail=avail, price=min(prices), key=f"{hh}/{p['handle']}"))
    for r in rows:
        r.update(kind=k, brand=tpl['bn'], host=tpl['host'], handle=p['handle'], created=(p.get('created_at') or '')[:10], published=(p.get('published_at') or '')[:10],
                 pre=bool(re.search(r'pre-?order|preorder', title + ' ' + p['handle'] + ' ' + ' '.join(p.get('tags') or []), re.I)), held=list(held), forced=why_forced,
                 ptype=p.get('product_type', ''), tags=(p.get('tags') or [])[:20], body=re.sub(r'<[^>]+>', ' ', p.get('body_html') or '')[:600])
        add(r)
forced = collections.defaultdict(dict)   # host -> handle -> why
LED = jload(REPO + 'config/new-products-ledger.json', {'rows': {}})['rows']
for k, r in LED.items():
    if r.get('fym') is True or (r.get('hold') or '').startswith('never') or r.get('kind', '').startswith('travel'): continue
    hh, hd = k.split('/', 1); forced[nohost(hh)][hd.lower()] = 'new-products ledger row (first seen ' + r.get('first_seen', '')[:10] + ')'
for x in jload(REPO + 'config/fym-pending-queue.json', {'items': []})['items']:
    t = handle_of(x.get('url', ''))
    # Dec 30: partner watch writes 'queued (photo flags first)', which was never read
    if t and re.search(r'pending|^queued', x.get('status', '')): forced[nohost(t[0])][t[1]] = 'FYM pending queue (added ' + x.get('added', '') + ')'
# the partner mat sweep (gate [100]): refresh it against the live build, then every full-size partner mat live > 2 days that is not
# in the app and not on config/partner-mat-sweep-ignore.json is forced in, whatever its launch date (the date window alone missed them)
if '--no-sweep' not in sys.argv:
    r_ = subprocess.run([sys.executable, REPO + 'builder/partner_mat_sweep.py', '--fym', B + '/index.html'], capture_output=True, text=True, timeout=900)
    print('  sweep:', (r_.stdout.strip().splitlines() or [r_.stderr.strip()[-200:]])[-1][:160])
try:
    SW = jload(REPO + 'config/partner-mat-sweep.json'); IG = jload(REPO + 'config/partner-mat-sweep-ignore.json'); IG_CH = False
    for dom, v in SW['stores'].items():
        sb = (IG.get('stores_before') or {}).get(re.sub(r'^(www\.|shop\.)', '', dom))
        for pub, t, hd in v.get('mats', []):
            k_ = re.sub(r'^(www\.|shop\.)', '', dom) + '/' + hd
            if (nohost(dom), hd.lower()) in HAVE or (k_ in IG['items'] and 'FYM auto photo check' not in str(IG['items'][k_])) or (sb and pub[:10] < sb['before']): continue
            why_ = ('brand removed from FYM by her decision (config/code-truth.json removed_brands)' if nrm(v.get('brand', '')) in REMOVED else
                    'not an FYM product by the auto rules (custom / personalised / accessory / mini: rules.json skip_regex)' if SKIP.search(t) else None)
            if why_:   # record it once so gate [100] stops asking for it
                IG['items'][k_] = {'name': t, 'reason': why_, 'added': datetime.date.today().isoformat(), 'by': 'FYM auto release'}; IG_CH = True; continue
            if (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(pub)).days < 2: continue
            forced[nohost(dom)].setdefault(hd.lower(), 'partner mat sweep: live since ' + pub[:10] + ', not in the app (gate [100])')
    if IG_CH: jsave(REPO + 'config/partner-mat-sweep-ignore.json', IG)
except Exception as e_: print('  sweep list not read:', e_)
def scan(hh):
    tpl = TPL[hh]; ps, err = products(tpl['host'])
    return hh, tpl, ps, err
with ThreadPoolExecutor(8) as ex:
    for hh, tpl, ps, err in ex.map(scan, sorted(TPL)):
        STORES[hh] = {'brand': tpl['bn'], 'products': len(ps), 'error': err}
        for p in ps:
            hd = p['handle'].lower()
            if (hh, hd) in HAVE: continue
            fw = forced[hh].get(hd)
            when = max((p.get('created_at') or '')[:10], (p.get('published_at') or '')[:10])
            if not fw and when < since and f'{hh}/{hd}' not in CARRY: continue   # carry: held by cap or pulled last run (build.py)
            card_rows(hh, tpl, p, fw)
# big-brand cap per release (newest first); the rest are held with the reason, and come next run
per = collections.Counter()
PRIO = re.compile('|'.join(re.escape(x) for x in RULES.get('priority', [])) or 'x^', re.I)
for c in sorted(CANDS.values(), key=lambda c: (bool(c.get('forced')) or bool(PRIO.search(c['name'])), c['published'] or c['created']), reverse=True):
    big = RULES['big_brands'].get(c['brand'])
    if big and not c['held']:
        per[c['brand']] += 1
        if per[c['brand']] > big['per_release']: c['held'].append(f"big-brand limit: {big['per_release']} per release, comes in a later run")
# ---------- 4. photos + sheets
IMG = W + '/img'; SH = W + '/sheets'
# Dec 19: last run's photo-check answers (decisions/sNN.json, sextra.json) must not be merged into this run's (stale s17-s23 were left over)
for d in (IMG, SH, W + '/decisions'):
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
def fetch(c):
    os.makedirs(f"{IMG}/{c['id']}", exist_ok=True); got = []
    for n, u in enumerate(c['imgs'][:8]):
        u = u if u.startswith('http') else 'https:' + u
        try:
            b = get(u + ('&' if '?' in u else '?') + 'width=1600', 60, binary=True)
            im = Image.open(io.BytesIO(b)); im.load(); im = im.convert('RGB'); im.thumbnail((1600, 1600))
            p = f"{IMG}/{c['id']}/{n}.jpg"; im.save(p, quality=92); got.append({'n': n, 'src': u, 'w': im.width, 'h': im.height})
        except Exception as e:
            got.append({'n': n, 'src': u, 'error': str(e)[:80]})
    c['photos'] = got
todo = [c for c in CANDS.values() if not c['held']]
with ThreadPoolExecutor(8) as ex: list(ex.map(fetch, todo))
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22); FS = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
except Exception: F = FS = ImageFont.load_default()
order = sorted(todo, key=lambda c: (c['brand'], c['kind'], c['name']))
for n, c in enumerate(order, 1): c['no'] = n
PER = 6; T = 260
for s in range(0, len(order), PER):
    rows = order[s:s + PER]; sheet = Image.new('RGB', (40 + 8 * (T + 12), len(rows) * (T + 60) + 10), 'white'); d = ImageDraw.Draw(sheet)
    for r, c in enumerate(rows):
        y = 10 + r * (T + 60)
        d.text((10, y), f"#{c['no']}  {c['kind'].upper()} · {c['brand']} · {c['name'][:70]}  ${c['price']:.0f}{'' if c['avail'] else ' · SOLD OUT'}{' · PREORDER' if c['pre'] else ''}", fill='black', font=F)
        for ph in c['photos']:
            if 'error' in ph: continue
            im = Image.open(f"{IMG}/{c['id']}/{ph['n']}.jpg"); im.thumbnail((T, T)); x = 20 + ph['n'] * (T + 12)
            sheet.paste(im, (x, y + 32)); d.text((x + 4, y + 34), 'abcdefgh'[ph['n']], fill='red', font=F)
            d.text((x + 4, y + 34 + T - 24), f"{ph['w']}x{ph['h']}", fill='blue', font=FS)
    sheet.save(f'{SH}/{s // PER + 1:02d}.jpg', quality=85)
    jsave(f'{SH}/{s // PER + 1:02d}.json', [{k_: c.get(k_) for k_ in ('no', 'id', 'kind', 'brand', 'name', 'price', 'avail', 'pre', 'photos', 'body')} for c in rows])
jsave(W + '/candidates.json', {'since': since, 'live': LIVEV, 'stores': STORES, 'candidates': sorted(CANDS.values(), key=lambda c: c.get('no', 9999))})
ST['since_used'] = since; save_state(ST)
held = [c for c in CANDS.values() if c['held']]; bad = [h_ for h_, s in STORES.items() if s['error']]
print(f"PREP {LIVEV}: {len(todo)} to photo-check ({collections.Counter(c['kind'] for c in todo)}), {len(held)} held, "
      f"{len(STORES) - len(bad)}/{len(STORES)} stores read (unreadable: {', '.join(bad) or 'none'}), sheets: {SH} ({(len(order) + PER - 1) // PER})")
