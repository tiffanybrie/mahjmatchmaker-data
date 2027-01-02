#!/usr/bin/env python3
"""Public 'Brand Watch' page (Tiffany Nov 10 8:01am; asked again 7:39pm). Built from config/brand-watch-curated.json,
partners only (no non-partners, no YMI), product news only. Output: site/livepatch/brand-watch/brand-watch.html
(self-contained; the same markup goes into a Squarespace code block on a HIDDEN /brand-watch page until she says yes)."""
import datetime, json, html, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
d = json.load(open(R + 'config/brand-watch-curated.json')); e = html.escape
# Nov 21: the week label is always the current Sun-Sat week (it sat on 'Nov 8 - Nov 14' for a week in the file)
_t = datetime.date.today(); _sun = _t - datetime.timedelta(days=(_t.weekday() + 1) % 7); _sat = _sun + datetime.timedelta(days=6)
d['week_label'] = f"Week of Sun {_sun:%b} {_sun.day} \u2013 Sat {_sat:%b} {_sat.day}"
# CUSTOMER-FACING WORDS ONLY (Tiffany Nov 11 11:33am: "Pushing Holly Berry" came from a brand email; that language is for us).
# `what` is what shoppers read: plain facts. Our notes go in `action`. The build refuses internal words.
_INTERNAL = re.compile(r"\bpush(ing|es|ed)?\b|affiliate|commission|\bdraft|waiting|her yes|tiffany|claude|codes post|album day|\bteaser\b|sneak peek|\bFYM\b|sca_ref|\bwe\b|\bour\b|told us|per (their|the) email|buyable|\bTBD\b", re.I)
_bad = [(k, x['brand'], x['what']) for k in ('this_week', 'just_dropped', 'sales', 'coming_soon') for x in d[k] if x.get('partner') and _INTERNAL.search(x['what'])]
_CS_WHEN = re.compile(r'no (name or |release )?date|not announced|date not|\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b|\d{1,2}/\d{1,2}|ships|arriv|christmas|week|today|tomorrow|out now|on sale now|preorder|pre-order', re.I)
_bad += [('coming_soon', x['brand'], x['what'] + '   <- say WHEN, or "No date yet" / "No name or date yet" (Tiffany Nov 11 11:40am)') for x in d['coming_soon'] if x.get('partner') and not x.get('hidden') and not _CS_WHEN.search(x['what'])]
if _bad:
    sys.exit('BRAND WATCH: internal wording in customer text (rewrite the `what` as plain facts):\n' + '\n'.join(f'  {k} | {b} | {w}' for k, b, w in _bad))
# --- Nov 10 9:43pm (Tiffany): links must be CONSISTENT. Rule: a Shop button only when there is something to buy
# (a product page that is in stock or on preorder), and every partner Shop button carries the code the same way.
# Products come from config/partner-products-snapshot.json (the partner watch's own store snapshot) so a restock
# with no URL in the note still gets its real product page + photo.
import unicodedata
from urllib.parse import urlparse, quote
SNAP = json.load(open(R + 'config/partner-products-snapshot.json'))
ROUTES = json.load(open(R + 'config/link-routes.json'))['brands']
AUTO = {h.replace('www.', '') for h in json.load(open(R + 'config/autoapply-hosts.json'))['hosts']}
norm = lambda t: unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
def route(brand):
    b = norm(re.sub(r'\s*\(.*?\)', '', brand)).replace('the ', '').strip()
    b = {'mah jongg maven': 'mahjjmaven'}.get(b, b)
    for k, v in ROUTES.items():
        kk = norm(k).replace('the ', '')
        if kk == b or kk.startswith(b) or b.startswith(kk): return v
    return {}
STOP = set('tiles tile mat mats rack racks set sets new back in stock restock restocked live now the and with of a for drop drops dropped launch launches mahjong mahj sold out pre order preorder full size christmas holiday holidays edition editions pink green red blue yellow white black gold mint teal lilac cream olive coral navy art deco teased tease season coming soon sneak peek collab collection gift card cards store tiles mats acrylic layers'.split())
TEASER = re.compile(r'tease|sneak peek|coming|soon|en route|no date|unannounced|awaiting|will|opened|store|deals start|comment ', re.I)
LIVEWORDS = re.compile(r'dropped|reservations open|taking orders|back in stock|\\bback\\b|in stock|live|restock|pre-?order|now taking orders|arrived|on sale', re.I)
SOLD = re.compile(r'sold out(?! now)|sold out again', re.I)
words = lambda t: {w for w in re.findall(r'[a-z]{3,}', norm(t)) if w not in STOP}
# Tiffany Nov 11 10:14am: tile sets are bigger news than mats/racks: a tile item's photo is the TILES, and tile news leads.
TILEY = lambda x: bool(re.search(r'\btiles?\b|tile set', x['what'], re.I)) and not re.search(r'clutch|bag|case|travel|rack', x['what'], re.I)
def product(x, hosts):
    for k in ('buy', 'url', 'source'):
        u = x.get(k) or ''
        m = re.search(r'/products/([^/?#%]+)', u.replace('%2F', '/'))
        if m:
            for h in hosts:
                for hk, P in SNAP.items():
                    if hk.replace('www.', '') == h.replace('www.', '') and m.group(1) in P: return hk, m.group(1), P[m.group(1)]
            return (urlparse(u).netloc or hosts[0] if hosts else ''), m.group(1), None
    if TEASER.search(x['what']): return None      # a tease / coming-soon line: nothing to buy yet
    if x.get('buy'): return None                    # an explicit buy link (even a store home page) beats any word-guess
    want = words(x['what']); best = None
    for hk, P in SNAP.items():
        if not any(hk.replace('www.', '') == h.replace('www.', '') for h in hosts): continue
        for hd, pr in P.items():
            sc = len(want & words(pr['title'])) + (3 if TILEY(x) and re.search(r'\btiles?\b|tile set', pr['title'], re.I) else 0)   # Nov 11: tiles beat mats for the photo
            if sc >= 1 and any(len(w) >= 5 for w in want & words(pr['title'])) and KIND_OK(x, pr) and (best is None or sc > best[0]): best = (sc, hk, hd, pr)
    return best[1:] if best else None
# Nov 11 12:07pm: a word-guess linked Noli June's "Sue Adores a Scallop" TABLE to their "Sue Puts Out The Good China" TABLECLOTH
# (shared word "Sue"). A guessed product must be the same KIND as the item (tiles / mat / rack / table / tablecloth), else no guess:
# then the item needs an explicit `buy` link (the partner watch sets it from the store).
def KIND_OK(x, pr):
    t = ((x.get('tag') or '') + ' ' + x['what']).lower(); title = pr['title'].lower()
    if re.search(r'table ?cloth', title) != re.search(r'table ?cloth', t) and ('table' in t or 'tablecloth' in title): return False
    if (pr.get('kind') or '').startswith('travel') and 'travel' not in t: return False
    k = (pr.get('kind') or '').replace('travel ', '')
    want = 'tiles' if re.search(r'\btiles?\b|tile set', x.get('tag') or '') else 'rack' if 'rack' in (x.get('tag') or '') else 'mat' if re.search(r'\bmats?\b', x.get('tag') or '') else ''
    return not want or not k or k == want
def bcode(brand):   # Nov 11 4:41pm: each brand's OWN code (Yellow Mountain = MAHJMATCH10-YMI-2025), never assume MAHJMATCH
    k = _ckey(brand); k2 = _ckey(_CTA.get(k, brand))
    t = next((v for kk, v in (_CT.get('terms') or {}).items() if _ckey(kk) in (k, k2)), {}) or {}
    return t.get('code') if t.get('code') and ' ' not in str(t.get('code')) else 'MAHJMATCH'
# Jan 1 2027 7:53pm (Tiffany): Miss Mahjong's starter sets showed '10% off' here but our code does not work on them. config/code-exclusions.json
# lists such products: no '% off', and the link carries our affiliate ref instead of the discount link.
try: _EXCL = json.load(open(R + 'config/code-exclusions.json'))['hosts']
except FileNotFoundError: _EXCL = {}
def excluded(u):
    u = (u or '').replace('%2F', '/'); m = re.search(r'/products/([^/?#%]+)', u)
    for h, L in _EXCL.items():
        if m and h in u:
            for r in L:
                if r['match'] in m.group(1): return f'https://{h}/products/{m.group(1)}?{r["ref"]}'
    return None
def shop(x):
    _ex = excluded(x.get('buy') or x.get('url'))
    if _ex: return (_ex, False), None
    if x.get('nocode') and x.get('buy'): return (x['buy'], False), None   # Nov 13: a sale our code can't be used with (Bespoke BF Nov 12-22): plain link, no code line
    r = route(x['brand']); hosts = r.get('store_hosts') or []; BC = quote(bcode(x['brand']))
    b = x.get('buy') or ''
    if b and '/products/' not in b.replace('%2F', '/') and not TEASER.search(x['what'].split(';')[0]):   # explicit store/collection link: use it as given
        code = r.get('route') == 'code-site'; h = urlparse(b).netloc.replace('www.', '')
        if code and h in AUTO and '/discount/' not in b: b = f'https://{urlparse(b).netloc}/discount/{BC}?redirect={quote(urlparse(b).path or "/")}'
        return (b, code), None
    hit = product(x, hosts)
    if not hit:
        head = x['what'].split(';')[0]
        # buyable but we can't pin the exact product (a sale, a collection, a store not in the snapshot):
        # send them to the brand's store with the code rather than leaving a live item with no button
        if hosts and r.get('route') == 'code-site' and (x.get('_sec') == 'sales' or (LIVEWORDS.search(head) and not TEASER.search(head) and not SOLD.search(head))) and 'comment ' not in head.lower():
            code = r.get('route') == 'code-site'; h = hosts[0]
            return ((f'https://{h}/discount/{BC}' if code and h.replace('www.', '') in AUTO else f'https://{h}/'), code), None
        return None, None
    host, handle, pr = hit
    head = x['what'].split(';')[0]   # 'Emerald back in stock; Ruby Red is sold out' -> judge the item, not its sibling
    fresh_live = bool(LIVEWORDS.search(head)) and not SOLD.search(head)   # the watch saw it newer than the snapshot
    code = r.get('route') == 'code-site' and 'no promo code' not in x['what'].lower()   # every code partner shows the code, auto-applied or typed
    path = f'/products/{handle}'
    u = (f'https://{host}/discount/{BC}?redirect={quote(path)}' if code and host.replace('www.', '') in AUTO else f'https://{host}{path}')
    # Nov 20 8:56am (Tiffany): "if there is a product page, you should link to it... Just because it's a coming soon... We should
    # link to it with our code." A product page that can't be bought right now (coming soon, teaser, sold out) gets a 'See it'
    # button with the code on the link; 'Shop' stays for things that can be bought now.
    if SOLD.search(head) and 'restock' not in head.lower(): return (u, code, 'See it'), (pr or {}).get('img')
    if TEASER.search(head) and not (pr or {}).get('avail'): return (u, code, 'See it'), (pr or {}).get('img')
    if pr is not None and not (pr.get('avail') or pr.get('pre') or fresh_live): return (u, code, 'See it'), pr.get('img')
    return (u, code), (pr or {}).get('img')
def clean(b): return re.sub(r'\s*\(image-only\)', '', b)
def stamp(f):   # Tiffany Nov 11 10:04am: every update timestamped (when WE posted it), like a live ticker
    if not f: return ''
    try:
        t = datetime.datetime.fromisoformat(f)
        return t.strftime('%a %-m/%-d') + (t.strftime(' · %-I:%M%p').replace('AM', 'am').replace('PM', 'pm') + ' ET' if 'T' in f else '')
    except Exception: return ''
# Tiffany Nov 11 10:23am: every partner gets a photo (be fair). If the snapshot doesn't have the product yet (brand-new drop),
# read the product's own image from its live page (/products/<handle>.js); teasers with no product page get an `img` in the list.
_LIVE = {}

# Dec 5 2026 (Tiffany 4:32pm, broken Charleston image on the live page): an `img` written as a repo path ('assets/...') is turned into a
# jsDelivr URL pinned to the commit that last changed that file; a path that is not committed yet stops the build.
_PINS = {}
def REPOIMG(path):
    import subprocess
    path = path.lstrip('./')
    if path not in _PINS:
        sha = subprocess.run(['git', '-C', R, 'log', '-1', '--format=%H', '--', path], capture_output=True, text=True).stdout.strip()
        if not sha: sys.exit(f'BRAND WATCH REFUSED: image {path} is not committed, so it cannot be pinned (git add --sparse + commit + push first)')
        _PINS[path] = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/{path}'
    return _PINS[path]
def live_img(x):
    import subprocess
    for k in ('buy', 'url', 'source'):
        u = (x.get(k) or '').replace('%2F', '/')
        m = re.search(r'https?://([^/]+)/.*?/products/([^/?#&]+)', u) or re.search(r'https?://([^/]+)/products/([^/?#&]+)', u)
        if not m or 'instagram' in m.group(1): continue
        key = m.group(1) + '/' + m.group(2)
        if key not in _LIVE:
            try:
                d = json.loads(subprocess.run(['curl', '-sL', '--max-time', '15', f'https://{m.group(1)}/products/{m.group(2)}.js'], capture_output=True, text=True).stdout)
                f = d.get('featured_image') or ''; _LIVE[key] = ('https:' + f) if f.startswith('//') else f
            except Exception: _LIVE[key] = ''
        if _LIVE[key]: return _LIVE[key]
    return None
# Nov 22 2026: text-only cards. An item with `noimg: true`, or any item of a brand in the data's `no_photo_brands` (Splash of Color), never gets a photo.
_NOPH = {b.lower() for b in d.get('no_photo_brands') or []}
NOPHOTO = lambda x: bool(x.get('noimg')) or clean(x['brand']).lower() in _NOPH
COPYPAGE = re.compile(r'/products/[^/?#]*-copy(?:-\d+)?(?:[/?#]|$)', re.I)
_NEWCUT = (datetime.datetime.now() - datetime.timedelta(days=7)).strftime('%Y-%m-%d')   # Nov 23: NEW only on items from the last 7 days
def line(x):
    # Nov 13 (Tiffany 11:22am): CMC built the Cabana Club page by copying Hunt Club ('the-hunt-club-edition-copy'); the page
    # pulled the HUNT CLUB photo. A copied product page carries the old product's photos, so it needs its own `img`.
    if x.get('partner') and not x.get('hidden') and not x.get('img') and COPYPAGE.search((x.get('buy') or x.get('url') or '').replace('%E2%84%A2', '')):
        sys.exit(f"BRAND WATCH REFUSED: {x['brand']} '{x['what'][:60]}' links a COPIED product page ({x.get('buy') or x.get('url')}); its photo may be the old product's. Set `img` to a photo of THIS product.")
    (lk, img) = shop(x); img = None if NOPHOTO(x) else (x.get('img') or img or live_img(x))
    if img and not re.match(r'https://', img): img = REPOIMG(img)   # Dec 5: 'assets/...' paths resolved against mahjmatchmaker.com and broke on the live page   # Nov 11: explicit photo > snapshot > the live product page; Nov 22: text-only items/brands get none
    when = ' · '.join(t for t in (x.get('day'), x.get('time')) if t)
    btn = ''
    if lk:
        u, code = lk[0], lk[1]; _lab = lk[2] if len(lk) > 2 else 'Shop'
        btn = f'<a class="bw-btn" href="{e(u)}" target="_blank" rel="noopener">{_lab}{" · use code MAHJMATCH" if code and 'tigre' not in x['brand'].lower() else ""}</a>' + (save_line(x['brand']) if code and not x.get('save_note') else '')
        if x.get('save_note'): btn += '<div class="bw-save">' + e(x['save_note']).replace('MAHJMATCH', '<b>MAHJMATCH</b>') + '</div>'   # Nov 21: a hand-written note under the button (e.g. 'Whether MAHJMATCH works on top of this sale is not confirmed yet.')
    st = stamp(x.get('found'))
    return img, (f'<div class="bw-item">' + (f'<div class="bw-stamp">Added {e(st)}</div>' if st else '') + f'<div class="bw-what">' + ('<span class="bw-kind bw-k-new">New</span>' if not RESTOCK(x) and x.get('_sec') != 'sales' and (x.get('found') or x.get('date') or '')[:10] >= _NEWCUT else '<span class="bw-kind bw-k-re">Restock</span>' if RESTOCK(x) else '') + f'{e(re.sub(r"^NEW:\s*", "", x["what"]))}</div>' + (f'<div class="bw-when">When: {e(when)}</div>' if when else '') + ''.join(f'<div class="bw-hist">Earlier{(" · " + e(stamp(h.get("found")))) if h.get("found") else ""}: {e(h["what"])}</div>' for h in (x.get('history') or [])) + btn + '</div>')
# NEWS RANK (Tiffany Nov 11 10:29am): a tile set (travel too: big ticket) > new racks > rack restocks > mat restocks.
# Brand-new beats a restock of something everyone has seen; brands known for something get their own order (config/brand-known-for.json).
def KIND(x):   # the item's tag decides first ("mat ... pair with Catrina tiles" is a mat), then the words
    t = (x.get('tag') or '').lower()
    if re.search(r'\btiles?\b|tile set', t): return 0
    if 'rack' in t: return 1
    if re.search(r'\bmats?\b', t): return 2
    w = x['what']
    if re.search(r'\btiles?\b|tile set|travel set', w, re.I) and not re.search(r'clutch|bag|case|numbered flower|pair with', w, re.I): return 0
    return 1 if re.search(r'\bracks?\b|pusher', w, re.I) else 2 if re.search(r'\bmats?\b', w, re.I) else 3
def _dates(x):   # the store's own (created, published) dates for the product this item links (config/partner-products-snapshot.json)
    for k in ('buy', 'url', 'source'):
        u = (x.get(k) or '').replace('%2F', '/')
        m = re.search(r'https?://(?:www\.)?([^/?]+)/.*?products/([^/?#&]+)', u)
        if not m: continue
        for dom, ps in SNAP.items():
            if isinstance(ps, dict) and dom.replace('www.', '') == m.group(1) and m.group(2) in ps:
                q = ps[m.group(2)]; return (q.get('created') or '')[:10], (q.get('published') or '')[:10]
    for h in x.get('handles') or []:
        for dom, ps in SNAP.items():
            if isinstance(ps, dict) and h in ps: return (ps[h].get('created') or '')[:10], (ps[h].get('published') or '')[:10]
    return '', ''
_AUTO = re.compile(r'^New (?:on their site|mats on their site|tile sets on their site|pieces on their site)', re.I)
def OLDLISTING(x):   # Dec 5 (Tiffany 4:31pm): OMM's Clear Acrylic racks (listed 2023) and Sunday's Blue Rattan mat (made Oct 29) led as NEW.
    # Published more than 21 days before we found it = a relisting / restock, whoever wrote the line. Created more than 21 days before
    # = a restock too when the line was written by the store watcher alone ("New on their site: ..."); brands build launch pages weeks
    # ahead, so a hand-written launch line (OMM Oasis, Bespoke x Brooks Brothers) is judged by its publish date only.
    if x.get('force_new'): return False
    c, pub = _dates(x); f = (x.get('found') or x.get('date') or '')[:10]
    if not f: return False
    age = lambda t: (datetime.date.fromisoformat(f) - datetime.date.fromisoformat(t)).days if t else -1
    # Dec 18 (Tiffany 6:10am, Bespoke Dragon Periwinkle: "You've got to stop putting restocks into the new section. That kills us."):
    # a store-watcher line we CANNOT date (no created / published date in the snapshot) is never called new. New has to be proven.
    if _AUTO.search(x['what']) and not c and not pub: return True
    return bool(_AUTO.search(x['what'])) and (age(pub) > 21 or age(c) > 21)   # hand-written lines carry `restock` themselves
RESTOCK = lambda x: not x.get('force_new') and (bool(x.get('restock')) or OLDLISTING(x) or bool(re.search(r'back in stock|\brestock', x['what'], re.I)) or (not x.get('new') and bool(re.search(r'\bback\b|coming back', x['what'], re.I))))   # Dec 8: 'back in stock' in the words is a restock even if the watcher flagged it new
# Dec 8 (Tiffany 12:46pm: "Stop saying new when it's not new. New is new... A restock is a restock"): an item the page treats as a
# restock never says "new". The store watcher's "New ... on their site: X" becomes "Back in stock: X"; a leading NEW/New is dropped.
for _k in ('this_week', 'just_dropped', 'coming_soon', 'sales'):
    for _x in d[_k]:
        if not RESTOCK(_x): continue
        _w = re.sub(r'^New (?:mats |tile sets |pieces |racks )?on their site:\s*', 'Back in stock: ', _x['what'])
        _w = re.sub(r'^(?:NEW|New)\s+', '', _w)
        _w = re.sub(r'\bis new on (?:their|the) (?:site|store)\b', 'is back in stock', _w)
        _x['what'] = _w[:1].upper() + _w[1:]; _x['new'] = False
try: KNOWN = {k.lower(): v for k, v in json.load(open(R + 'config/brand-known-for.json')).items() if not k.startswith('_')}
except Exception: KNOWN = {}
def RANK(x):
    k = KNOWN.get(clean(x['brand']).lower())
    if k: return (k.index(['tiles', 'racks', 'mats', 'other'][KIND(x)]) if ['tiles', 'racks', 'mats', 'other'][KIND(x)] in k else 9, RESTOCK(x))   # her order for that brand: kind first
    return (0 if KIND(x) == 0 else 1, RESTOCK(x), KIND(x))   # default: any tile set, then new before restock, then racks > mats
# SAVINGS LINE (Tiffany Nov 11 11:41am): under every code button, say exactly what the code gets you at that brand,
# from config/code-truth.json (Maison Mahj = free shipping on tile sets, not a %). Tigre de Tartan's code is image-only: no typed line.
_CT = json.load(open(R + 'config/code-truth.json'))
_ckey = lambda b: re.sub(r'[^a-z0-9]', '', clean(b).lower().replace('&', 'and').replace('tartán', 'tartan'))
_CTA = {_ckey(k): v for k, v in (_CT.get('aliases') or {}).items() if isinstance(v, str)}
def save_line(brand):
    k = _ckey(brand); k2 = _ckey(_CTA.get(k, brand))
    t = next((v for kk, v in (_CT.get('terms') or {}).items() if _ckey(kk) in (k, k2)), {})
    pct = t.get('pct') if t else None
    if pct is None: pct = next((v for kk, v in _CT['pct'].items() if _ckey(kk) in (k, k2) or _ckey(kk).startswith(k) or k.startswith(_ckey(kk))), None)
    if t.get('code_visible') == 'image_only' or 'tigre' in k: return ''
    b = clean(brand)
    if t.get('perk'): what = 'for ' + t['perk'].replace('complimentary', 'free')
    elif pct: what = f'to save {pct}%' + (f' on orders over ${t["min_order"]}' if t.get('min_order') else '') + (f' (not on {t["scope"].replace("excludes ", "")})' if str(t.get('scope', '')).startswith('excludes') else '')
    else: what = ''
    code = (t.get('code') if t else None) or 'MAHJMATCH'   # Nov 11 4:41pm: Yellow Mountain's code is MAHJMATCH10-YMI-2025, never plain MAHJMATCH
    return f'<div class="bw-save">Use code <b>{e(code)}</b> at {e(b)}' + (f' {e(what)}' if what else '') + '.</div>'
CAP = 2   # Tiffany Nov 11 10:17am: big-inventory brands (Let's Be Besties: 175 new mats) can't dominate; 2 per brand per section, then "See all"
bslug = lambda b: re.sub(r'[^a-z0-9]+', '-', clean(b).lower()).strip('-')
def card(group, cap=CAP, label=''):
    rank = sorted(group, key=(lambda x: (x.get('date') or '9999', RANK(x))) if label in ('Coming soon', 'On the calendar') else (lambda x: (RESTOCK(x), RANK(x))))   # Nov 11 10:29am news rank inside a brand; Dec 3: new always before restock
    shown = rank[:cap] if cap else rank
    parts = [line(x) for x in shown]; img = next((i for i, _ in parts if i), None)
    pic = f'<img class="bw-img" src="{e(img)}" alt="" loading="lazy">' if img else ''
    more = (f'<a class="bw-more" href="#{bslug(group[0]["brand"])}">+{len(group) - cap} more · see everything from {e(clean(group[0]["brand"]))} &rarr;</a>' if cap and len(group) > cap else '')
    return f'<article class="bw-card">{pic}<div class="bw-body"><div class="bw-brand">{e(clean(group[0]["brand"]))}' + (f'<span class="bw-tag bw-t-{bslug(label)}">{e(label)}</span>' if label else '') + f'</div>{"".join(h for _, h in parts)}{more}</div></article>'
try:
    _TW = json.load(open(R + 'config/ig-watch-tiers.json'))
    _TA = [b.lower() for b in _TW.get('A_every_run', [])]; _TB = [b.lower() for b in _TW.get('B_morning_and_evening', [])]
except Exception: _TA, _TB = [], []
def TIER(x):   # Tiffany Nov 23 10:51pm: top-tier brands lead every section (ig-watch-tiers A in her order, then B)
    b = clean(x['brand']).lower().replace('virora mahjong', 'virora')
    for i, t in enumerate(_TA):
        if t in b or b in t: return i
    return 100 + (min([i for i, t in enumerate(_TB) if t in b or b in t] or [99]))
def grouped(L, keep=False):
    order, G = [], {}
    for x in L:
        k = clean(x['brand']); (order.append(k) if k not in G else None); G.setdefault(k, []).append(x)
    gs = [G[k] for k in order]
    if keep: return gs   # Dec 5: urgency sections keep their own order (soonest launch / biggest news first), not brand tier
    # Nov 22 2026: `order` on an item (low first, default 50) places its brand card ahead of the usual sort: the Black Friday groups
    # (code works 11-19, not confirmed 21-29, no code yet 31-39, no-stack sales 90) and Splash of Color at the bottom (99).
    return sorted(gs, key=lambda g: (min(x.get('order', 50) for x in g), min(BIG(x) for x in g) if 'BIG' in globals() else 1, min(TIER(x) for x in g), min(RANK(x)[:1] for x in g)))   # stable: tile news first, then the rest in date order
# Nov 22 2026: permanent exclusions live in the data (`never_show`: brand + pattern), e.g. Royal's Heirloom Crown Jewels. A visible
# item of that brand whose text or link matches is dropped here on every build, so a re-added item can never reach the page.
_NEVER = [(norm(n['brand']), re.compile(n['pattern'], re.I)) for n in d.get('never_show') or []]
def NEVER(x):
    t = ' '.join(str(x.get(k) or '') for k in ('what', 'buy', 'url'))
    hit = any(b in norm(x.get('brand', '')) and p.search(t) for b, p in _NEVER)
    if hit and not x.get('hidden'): print('BRAND WATCH: never_show dropped: ' + x['brand'] + ' | ' + x['what'][:80], file=sys.stderr)
    return hit
P = lambda L: [x for x in L if x.get('partner') and not x.get('hidden') and not NEVER(x) and 'yellow mountain' not in x.get('brand', '').lower() and 'ymi' not in x.get('brand', '').lower()]
for _k in ('this_week', 'sales', 'coming_soon', 'just_dropped'):
    for _x in d[_k]: _x['_sec'] = _k
# Tiffany Nov 11 10:04am: launches first, then just dropped, then sales, then coming soon; newest first; no item twice.
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).strftime('%Y-%m-%d')
LIVE = re.compile(r'\blive\b|back in stock|restock(ed)?\b|arrived|in stock|sold out', re.I)
launch, dropped = [], []
for x in d['this_week']:
    (launch if (x.get('date') or '') >= TODAY and (re.search(r'\blaunch', x['what'], re.I) or not LIVE.search((x.get('time') or '') + ' ' + x['what'])) else dropped).append(x)
dropped += d['just_dropped']
seen = set()
def uniq(L):
    out = []
    for x in L:
        k = (clean(x['brand']).lower(), re.sub(r'\W+', ' ', x['what'].lower())[:40])
        if k in seen: continue
        seen.add(k); out.append(x)
    return out
newest = lambda L: sorted(L, key=lambda x: x.get('found') or x.get('date') or '', reverse=True)
cut = (datetime.datetime.now() - datetime.timedelta(days=10)).strftime('%Y-%m-%d')
BIG = lambda x: 0 if ('oh my mahjong' in x['brand'].lower() and TILEY(x)) else 1   # Tiffany Nov 11 10:22am: OMM tile launch day always leads
# SALES (Tiffany Dec 9 10:30am, replaces Nov 11 'only on her yes': "If it's a sale then it goes in the sale section. Why was this
# brought to me?"): every partner sale shows in Sale automatically; only `approved: false` (her explicit no) or `hidden` keeps one off.
# Black Friday is a standing yes (too big to hide) and gets its own section at the very top; a huge sale (OMM warehouse) she
# approves with `big: true` leads too. "On sale now" read like "for sale": the section is just "Sale".
ALLS = d['sales'] + [x for x in d['coming_soon'] + d['this_week'] + d['just_dropped'] if x.get('bf')]
BF = [x for x in ALLS if x.get('bf')]
SALE = [x for x in d['sales'] if not x.get('bf') and x.get('approved') is not False]
# TODAY (Tiffany Nov 30 12:47pm: "do we need a launching today section?... This is today's calendar... so they can plan their purchases
# and not get locked out"): every item whose date is today (launches, drops, reveals) and every sale that ends today leads the page.
_tdl = datetime.datetime.strptime(TODAY, '%Y-%m-%d').strftime('%a %-m/%-d')
def _istoday(x):
    if (x.get('date') or '')[:10] == TODAY and x.get('_sec') != 'sales' and not x.get('bf'): return True
    return (x.get('ends') or '')[:10] == TODAY or (((x.get('date') or '')[:10] == TODAY) and re.search(r'tonight|today only|ends today', (x.get('time') or '') + ' ' + x['what'], re.I))
TDY = [x for x in d['this_week'] + d['coming_soon'] + d['just_dropped'] + d['sales'] if _istoday(x) and (x.get('_sec') != 'sales' or x.get('bf') or x.get('approved') is not False)]
launch = [x for x in launch if (x.get('date') or '')[:10] > TODAY]
_cut3 = (datetime.datetime.strptime(TODAY, '%Y-%m-%d') - datetime.timedelta(days=3)).strftime('%Y-%m-%d')
# Dec 8 (Tiffany 12:54pm: Maison Mahj's Nov 14 mats and Noli June's table kept showing as new): an item's age is its OWN date (when it
# dropped), not when the watcher re-found it; an item with no date at all is never new, just dropped or back in stock.
AGE = lambda x: (x.get('date') or x.get('found') or '')[:10]
NEW3 = lambda x: not RESTOCK(x) and (x.get('new') or re.search(r'\bnew\b', x['what'], re.I)) and AGE(x) >= _cut3 and not TEASER.search(x['what'].split(';')[0]) and x.get('_sec') != 'sales'
# URGENCY FIRST (Tiffany Dec 5 4:31pm: "Brand Watch is a useless page right now. It doesn't tell people any of the urgent things they
# need to know... Bespoke's Brooks Brothers set launching Monday with a date and a time... buried under coming soon"; OMM's clear racks and
# Sunday's Blue Rattan (both restocks) led as new). The page reads like a calendar of what a shopper must act on:
#   1. On the calendar: every launch / pre-sale / reveal with a date in the next 7 days, soonest first (date + time).
#   2. Today: new things that went live today (no restocks).
#   3. New this week: new products from the last 3 days, ranked by how big the news is (tile sets > mats > racks > accessories),
#      photo before no photo; a store listing created long before we found it is a relisting, never "new".
#   4. deals, just dropped (new only), sale, coming soon (dated first, soonest first), and LAST: Back in stock.
_wk = (datetime.datetime.strptime(TODAY, '%Y-%m-%d') + datetime.timedelta(days=7)).strftime('%Y-%m-%d')
def TKEY(x):   # clock time in ET minutes for ordering ('9am CT' = 10am ET)
    t = (x.get('time') or '') + ' ' + x['what']
    m = re.search(r'\b(\d{1,2})(?::(\d\d))?\s*(am|pm)\s*(ET|CT|EST|CST|PT|MT)?', t, re.I)
    if not m: return 9999
    h = int(m.group(1)) % 12 + (12 if m.group(3).lower() == 'pm' else 0); mi = int(m.group(2) or 0)
    z = (m.group(4) or 'ET').upper(); h += {'CT': 1, 'CST': 1, 'MT': 2, 'PT': 3}.get(z, 0)
    return h * 60 + mi
DATED = lambda x: TODAY <= (x.get('date') or '')[:10] <= _wk and not RESTOCK(x) and x.get('_sec') in ('coming_soon', 'this_week') and not x.get('bf') and (x.get('_sec') == 'coming_soon' or (x.get('date') or '')[:10] > TODAY or TKEY(x) < 9999 and not LIVE.search(x.get('time') or ''))
CAL = [x for x in d['coming_soon'] + d['this_week'] if DATED(x)]
HASIMG = lambda x: 0 if (x.get('img') or (not NOPHOTO(x) and (x.get('buy') or x.get('url') or x.get('handles')))) else 1
IMPORTANCE = lambda x: (HASIMG(x), KIND(x) if KIND(x) != 1 else 2.5, TIER(x))   # tiles 0, mats 2, racks 2.5, other 3
# Dec 18 2026 (Tiffany 6:10am; errors B5): NEW MUST BE PROVEN. An item renders in Today / New this week / Just dropped only with a
# recorded new_proof (store published date, the brand's own launch email, or its own post: scripts/watch/new_proof.py fills it).
# Unproven items stay off the New sections and are printed here so the watch run proves them; brand_watch_gate.py [13] checks it.
PROVEN = lambda x: bool(x.get('new_proof') or x.get('force_new'))
for _x in d['this_week'] + d['just_dropped']:
    if not _x.get('hidden') and not RESTOCK(_x) and not PROVEN(_x) and (_x.get('new') or re.search(r'\bnew\b', _x['what'], re.I)) and AGE(_x) >= _cut3:
        print('BRAND WATCH: not shown as new, no new_proof (run scripts/watch/new_proof.py): ' + _x['brand'] + ' | ' + _x['what'][:70], file=sys.stderr)
sec = [('On the calendar', uniq(P(sorted(CAL, key=lambda x: ((x.get('date') or '')[:10], TKEY(x)))))),
       ('Today', uniq(P(sorted([x for x in TDY if not RESTOCK(x) and (x.get('_sec') == 'sales' or PROVEN(x))], key=lambda x: (BIG(x), 0 if x.get('_sec') != 'sales' else 1, IMPORTANCE(x)))))),
       ('New this week', uniq(P(sorted([x for x in d['just_dropped'] + d['this_week'] if NEW3(x) and PROVEN(x)], key=lambda x: (BIG(x), IMPORTANCE(x), ''.join(chr(255 - ord(c)) for c in (x.get('found') or x.get('date') or ''))))))),
       ('Black Friday + Cyber Monday deals still on', uniq(P(BF))),
       ('Big sale', uniq(P(newest([x for x in SALE if x.get('big')])))),
       ('Coming this week', uniq(P(sorted(launch, key=lambda x: (BIG(x), x.get('date') or '', TKEY(x)))))),
       ('Just dropped', uniq(P(sorted([x for x in dropped if not x.get('bf') and not RESTOCK(x) and PROVEN(x) and AGE(x) >= cut], key=lambda x: (IMPORTANCE(x)[:2], ''.join(chr(255 - ord(c)) for c in (x.get('found') or x.get('date') or ''))))))),
       ('Sale', uniq(P(newest([x for x in SALE if not x.get('big')])))),
       ('Coming soon', uniq(P(sorted([x for x in d['coming_soon'] if not x.get('bf') and not RESTOCK(x) and not ((x.get('date') or '9999') < TODAY and print('BRAND WATCH: past-dated Coming soon item skipped (move it to Just dropped): ' + x['brand'] + ' | ' + x['what'][:60], file=sys.stderr) is None)], key=lambda x: ((x.get('date') or '9999')[:10], 0 if re.search(r'this week|next week|tomorrow|early access|pre-?order', (x.get('time') or '') + ' ' + x['what'], re.I) else 1, HASIMG(x), KIND(x)))))),
       ('Back in stock', uniq(P(newest([x for x in d['this_week'] + d['just_dropped'] + d['coming_soon'] if RESTOCK(x) and not x.get('bf') and AGE(x) >= cut]))))]
# KEEP THE FEED CURRENT AND SHORT (Tiffany Dec 8 2026 12:54pm). Runs on every build, after the sections are chosen:
#  1. SUPERSEDED: a brand's "listed on their site, not yet available" / teaser row goes once that brand has a newer row (My Fair's
#     'Something New is Baking' bread teaser sat under the Panera launch); a brand's store row that names the same product as its
#     calendar item goes too (Tigre's old Scalamandre store listing under the 4pm drop).
#  2. STILL "NOT YET AVAILABLE"? Each such row older than 2 days is re-read from the store at build: on sale now = says so; gone = dropped.
#  3. BIG-INVENTORY BRANDS (config/brand-watch-rollup.json): their new mats become ONE row, "New mat drop from <brand>", linking their
#     own what's-new page. Tile sets still get their own row.
#  4. CAP: any other brand shows at most `cap` rows per group (new / back in stock), then "Plus N more".
_RU = json.load(open(R + 'config/brand-watch-rollup.json')); _RCAP = _RU.get('cap', 3); _RB = {k.lower(): v for k, v in _RU['brands'].items()}
_NYA = re.compile(r'not yet available|listed on their site|marked coming soon|sneak peek|teaser', re.I)
_WSTOP = STOP | set('their site store available order now out open preorder pre-order collection listed details date yet new mats tile sets each with made limited first second'.split())
_words = lambda x: {w for w in re.findall(r"[a-z][a-z'é]{4,}", (x.get('what') or '').lower()) if w not in _WSTOP} - set(re.findall(r"[a-z][a-z'é]{4,}", x['brand'].lower()))
def _live_state(x):
    u = x.get('buy') or x.get('url') or ''
    m = re.search(r'https?://(?:www\.)?([^/?]+)/.*?products/([^/?#&]+)', u.replace('%2F', '/'))
    if not m: return None
    try:
        r = subprocess.run(['curl', '-sL', '-A', 'Mozilla/5.0', '--max-time', '15', '-w', '\n%{http_code}', f'https://{m.group(1)}/products/{m.group(2)}.js'], capture_output=True, text=True).stdout
        body, code = r.rsplit('\n', 1)
        if code.strip() == '404': return 'gone'
        return 'available' if json.loads(body).get('available') else 'not yet'
    except Exception: return None
import subprocess
_GRP = {'Today': 'new', 'New this week': 'new', 'Just dropped': 'new', 'Back in stock': 'back'}
_cal_by_brand = {}
for x in dict(sec).get('On the calendar', []): _cal_by_brand.setdefault(clean(x['brand']).lower(), []).append(_words(x))
_newest = {}
for t, L in sec:
    if t in _GRP or t == 'On the calendar':
        for x in L:
            b = clean(x['brand']).lower(); _newest[b] = max(_newest.get(b, ''), x.get('found') or x.get('date') or '')
_count, _roll, _sec2, _last = {}, {}, [], {}
for t, L in sec:
    g = _GRP.get(t)
    if not g: _sec2.append((t, L)); continue
    out = []
    for x in L:
        b = clean(x['brand']).lower(); xf = x.get('found') or x.get('date') or ''
        if _NYA.search(x['what']) and not x.get('keep'):
            if _newest.get(b, '') > xf and _newest[b][:10] > xf[:10]:
                print(f'BRAND WATCH: superseded by a newer {x["brand"]} item, dropped: {x["what"][:70]}', file=sys.stderr); continue
            if AGE(x) and AGE(x) < (datetime.datetime.strptime(TODAY, '%Y-%m-%d') - datetime.timedelta(days=2)).strftime('%Y-%m-%d'):
                st = _live_state(x)
                if st == 'gone': print(f'BRAND WATCH: store page gone, dropped: {x["brand"]} | {x["what"][:70]}', file=sys.stderr); continue
                if st == 'available':
                    x = dict(x); x['what'] = re.sub(r'\s*is listed on their site,? not yet available to order\.?.*$', ' is available to order now.', x['what']); print(f'BRAND WATCH: now on sale, wording updated: {x["brand"]} | {x["what"][:70]}', file=sys.stderr)
                elif st == 'not yet': print(f'BRAND WATCH: still not on sale ({AGE(x)}), kept: {x["brand"]} | {x["what"][:70]}', file=sys.stderr)
        if any(len(_words(x) & cw) >= 2 for cw in _cal_by_brand.get(b, [])) and x.get('_sec') != 'coming_soon':
            print(f'BRAND WATCH: same product as its calendar item, dropped: {x["brand"]} | {x["what"][:70]}', file=sys.stderr); continue
        if b in _RB and KIND(x) != 0:
            k = (g, b)
            if k not in _roll:
                _roll[k] = {'brand': x['brand'], 'partner': True, '_sec': x.get('_sec'), 'found': x.get('found'), 'date': x.get('date'), 'tag': 'mat', 'force_new': g == 'new',
                            'restock': g == 'back', 'img': x.get('img'), 'buy': _RB[b], 'url': _RB[b], '_names': [], 'what': ''}
                out.append(_roll[k])
            nm = x['what'].split(':', 1)[1] if ':' in x['what'][:40] else re.sub(r'^(?:The|New|NEW)\s+', '', x['what'])
            nm = re.sub(r'\s+(?:is|are)\s+(?:new\s+)?(?:on|in|back).*$|\s+(?:is|are)\s+new.*$', '', nm.strip()).rstrip('.')
            if not _roll[k].get('img'): _roll[k]['img'] = x.get('img')
            _roll[k]['_extra'] = _roll[k].get('_extra', 0) + sum(int(m) for m in re.findall(r'(\d+) more', nm))
            _roll[k]['_names'] += [n.strip() for n in re.split(r',\s*(?:and\s+)?|\s+and\s+', nm) if n.strip() and not re.match(r'\d+ more', n.strip())]
            continue
        k = (g, b); _count[k] = _count.get(k, 0) + 1
        if _count[k] > _RCAP:
            prev = _last[k]; prev['_more'] = prev.get('_more', 0) + 1; continue
        out.append(x); _last[k] = x
    _sec2.append((t, out))
for (g, b), r in _roll.items():
    names = list(dict.fromkeys(r.pop('_names'))); bn = clean(r['brand']); _ex = r.pop('_extra', 0)
    _ls = ', '.join(names[:3]) + (f' and {len(names) - 3 + _ex} more' if len(names) + _ex > 3 else '')
    r['what'] = (f'New mat drop from {bn}. Including {_ls}. See everything new on their site.' if g == 'new' else f'Back in stock at {bn}: {_ls}.')
sec = _sec2
UNCAPPED = ('On the calendar', 'Today', 'New this week')
KEEP = ('On the calendar', 'Today', 'New this week', 'Just dropped', 'Coming soon')   # Dec 3: never bury a new launch under "+N more" in the top sections
body = ''.join(f'<section class="bw-sec"><h2>{t}</h2><div class="bw-grid">{"".join(card(g, cap=(0 if t in UNCAPPED else CAP), label=t) for g in grouped(L, keep=t in KEEP))}</div></section>' for t, L in sec if L)
# One page per brand (Tiffany Nov 11 10:17am): every brand's full list lives on its own page; the main page feeds from them.
# In the preview these are #<brand> views of the same file; on the website they become /brand-watch/<brand> pages.
_allb = {}
for t, L in sec:
    for x in L: _allb.setdefault(bslug(x['brand']), (clean(x['brand']), []))[1].append((t, x))
bpages = ''.join(f'<section class="bw-bpage" id="p-{k}" hidden><a class="bw-back" href="#">&larr; All brands</a><h2 class="bw-bh">{e(n)}</h2>'
                 + ''.join(f'<h3 class="bw-bsec">{t}</h3><div class="bw-grid">' + ''.join(card([x], cap=0, label=t) for x in sorted([x for tt, x in L if tt == t], key=RANK)) + '</div>' for t in dict.fromkeys(tt for tt, _ in L))   # Nov 11 10:21am: full page = a photo on every item we have one for
                 + '</section>' for k, (n, L) in _allb.items())
body = f'<div id="bw-main">{body}</div>{bpages}'

page = f'''<title>Brand Watch</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
:root{{--bg:#fbf6ef;--card:#ffffff;--ink:#1d2b4f;--navy:#054689;--pink:#c8325f;--muted:#5a6b85;--line:#ecdfd2}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--bg:#141a2b;--card:#1d2540;--ink:#eef1f8;--navy:#9cc2ff;--pink:#ff8fb1;--muted:#a9b3c9;--line:#2c3656;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#141a2b;--card:#1d2540;--ink:#eef1f8;--navy:#9cc2ff;--pink:#ff8fb1;--muted:#a9b3c9;--line:#2c3656;color-scheme:dark}}
body{{background:var(--bg);color:var(--ink);font:16px/1.45 Georgia,'Times New Roman',serif}}
.bw{{max-width:1100px;margin:0 auto;padding-block:28px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
.bw h1{{font-size:clamp(30px,6vw,46px);color:var(--navy);margin:0 0 6px;text-wrap:balance}}
.bw-intro{{color:var(--muted);max-width:62ch;margin:0 0 8px}}
.bw-week{{font:600 13px/1 system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--pink)}}
.bw-sec h2{{font-size:22px;color:var(--navy);margin:34px 0 12px;padding-bottom:8px;border-bottom:2px solid var(--line)}}
.bw-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}}
.bw-card{{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column;min-width:0}}
.bw-img{{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;background:var(--line);max-width:100%}}
.bw-body{{padding:14px 18px 16px;display:flex;flex-direction:column;gap:12px}}
.bw-item{{display:flex;flex-direction:column;gap:6px}}
.bw-item+.bw-item{{border-top:1px solid var(--line);padding-top:12px}}
.bw-brand{{font:700 13px/1.2 system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--pink)}}
.bw-what{{font-size:17px}}
.bw-stamp{{font:600 12px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--pink)}}
.bw-updated{{font:500 14px system-ui,sans-serif;color:var(--muted);margin:0 0 4px}}
.bw-more{{font:600 14px system-ui,sans-serif;color:var(--pink);text-decoration:none;margin-top:4px}}
.bw-back{{font:600 14px system-ui,sans-serif;color:var(--navy);text-decoration:none;display:inline-block;margin-top:18px}}
.bw-bh{{font-size:30px;color:var(--navy);margin:10px 0 0}}
.bw-bsec{{font-size:18px;color:var(--navy);margin:22px 0 10px}}
.bw-kind{{display:inline-block;margin-right:6px;font:700 10px/1 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:3px 6px;border-radius:4px;vertical-align:1px}}.bw-k-new{{background:#e8457a;color:#fff}}.bw-k-re{{background:var(--line);color:var(--navy)}}
.bw-hist{{margin-top:4px;font-size:12px;color:var(--muted,#5a6478);border-left:2px solid var(--line);padding-left:8px}}
.bw-save{{margin-top:6px;font-size:12.5px;color:var(--muted,#5a6478)}}.bw-save b{{letter-spacing:.04em}}
.bw-tag{{display:inline-block;margin-left:8px;vertical-align:1px;font:700 10px/1 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:4px 8px;border-radius:999px;background:var(--line);color:var(--navy)}}
.bw-t-launching-now{{background:var(--pink);color:#fff}}
.bw-t-just-dropped{{background:var(--navy);color:var(--bg)}}
.bw-t-sale{{background:#e7b33c;color:#1d2b4f}}
.bw-t-black-friday-deals,.bw-t-black-friday-cyber-monday-deals-still-on{{background:#111;color:#fff}}
.bw-t-big-sale{{background:#e7b33c;color:#1d2b4f}}
.bw-sec h2{{position:sticky;top:env(safe-area-inset-top,0px);background:var(--bg);z-index:2;padding-top:8px}}
.bw-when{{font:500 13px system-ui,sans-serif;color:var(--muted)}}
.bw-btn{{align-self:flex-start;margin-top:4px;background:var(--navy);color:var(--bg);text-decoration:none;font:600 14px system-ui,sans-serif;padding:8px 14px;border-radius:999px}}
</style>
<div class="bw"><div class="bw-week">{e(d.get("week_label",""))}</div><h1>Brand Watch</h1>
<p class="bw-updated">Last updated {e(stamp(d.get("updated")))}</p>
<p class="bw-intro">New tile sets, mats, racks, restocks and sales from our partner brands, updated through the day. Use code MAHJMATCH at checkout to save.</p>
{body}</div>
<script>(function(){{function r(){{var h=(location.hash||'').slice(1),p=h&&document.getElementById('p-'+h);document.getElementById('bw-main').hidden=!!p;document.querySelectorAll('.bw-bpage').forEach(function(s){{s.hidden=s!==p}});if(p)window.scrollTo(0,0)}}window.addEventListener('hashchange',r);r()}})();</script>'''
open(R + 'site/livepatch/brand-watch/brand-watch.html', 'w').write(page); print(sum(len(L) for _, L in sec), 'items')

# --- REDESIGN BLOCK (Tiffany's YES Dec 7 2026 10:02am; spec site/livepatch/brand-watch-redesign-dec07/README.md, mock mock.html) ---
# Same items, same rules (the `sec` list above carries every wording / sales / link-route / never_show rule); new layout: ONE code banner,
# "On the calendar" swipe row, sticky tabs + brand filter, compact rows. No visitor-facing "Added" stamps, "Earlier" history lines or repeated
# "Use code" sentences. NO BLANK IMAGES (her Dec 7 complaint): every photo URL is fetched at build; anything that is not a 200 image becomes a
# text-only row (no picture box at all) and is listed in the run output; the page also removes a picture box in the browser if a photo fails later.
import subprocess, concurrent.futures as _cf
_BW = R + 'site/livepatch/brand-watch/'
_style = open(_BW + 'bw2-style.html').read(); _script = open(_BW + 'bw2-script.html').read()
_KINDOF = {'On the calendar': 'cal', 'Today': 'new', 'New this week': 'new', 'Just dropped': 'new', 'Black Friday + Cyber Monday deals still on': 'sale',
           'Big sale': 'sale', 'Sale': 'sale', 'Coming this week': 'soon', 'Coming soon': 'soon', 'Back in stock': 'back'}
_GROUPS = [('new', 'New and just dropped', 'new-this-week', ('today', 'just-dropped')), ('sale', 'Sales', 'sales', ('black-friday', 'big-sale')),
           ('soon', 'Coming soon', 'coming-soon', ('this-week',)), ('back', 'Back in stock', 'back-in-stock', ())]
_TABS = [('all', 'All'), ('new', 'New'), ('sale', 'Sales'), ('soon', 'Coming soon'), ('back', 'Back in stock')]
def saving_pill(brand):   # the saving is the pill (README 3); never for a brand whose code is image-only (Tigre) or has no percent / shipping perk
    k = _ckey(brand); k2 = _ckey(_CTA.get(k, brand))
    t = next((v for kk, v in (_CT.get('terms') or {}).items() if _ckey(kk) in (k, k2)), {}) or {}
    if t.get('code_visible') == 'image_only' or 'tigre' in k: return '', ''
    pct = t.get('pct') if t else None
    if pct is None: pct = next((v for kk, v in _CT['pct'].items() if _ckey(kk) in (k, k2) or _ckey(kk).startswith(k) or k.startswith(_ckey(kk))), None)
    code = bcode(brand); extra = '' if code == 'MAHJMATCH' else f' · code {code}'
    q = ''
    if t.get('min_order'): q += f'Code applies to orders over ${t["min_order"]}. '
    if str(t.get('scope', '')).startswith('excludes'): q += f'Not valid on {t["scope"].replace("excludes ", "")}. '
    if t.get('perk'): return ('free shipping' + extra, q) if 'shipping' in t['perk'] else ('', '')
    return ((f'{pct}% off' + extra) if pct else '', q.strip())
def split_text(t):
    t = re.sub(r'^NEW:\s*', '', t); p = re.split(r'(?<=[.!?])\s+(?=[A-Z])', t, maxsplit=1)
    return (p[0], p[1]) if len(p) == 2 and len(p[0]) >= 30 else (t, '')   # a short first piece ("Game.Set.Mahj!") is not a sentence break
def idata(x, label):
    if x.get('partner') and not x.get('hidden') and not x.get('img') and COPYPAGE.search((x.get('buy') or x.get('url') or '').replace('%E2%84%A2', '')):
        sys.exit(f"BRAND WATCH REFUSED: {x['brand']} '{x['what'][:60]}' links a COPIED product page; set `img` to a photo of THIS product.")
    (lk, img) = shop(x); img = None if NOPHOTO(x) else (x.get('img') or img or live_img(x))
    if img and not re.match(r'https://', img): img = REPOIMG(img)
    head, rest = split_text(x['what']); sv, q = saving_pill(x['brand']) if (lk and lk[1] and not x.get('nocode')) else ('', '')
    note = x.get('save_note') or q
    if x.get('_more'): note = (note + ' ' if note else '') + f'Plus {x["_more"]} more new from {clean(x["brand"])} on their site.'
    return {'brand': clean(x['brand']), 'slug': bslug(x['brand']), 'head': head, 'rest': rest, 'what': re.sub(r'^NEW:\s*', '', x['what']),
            'when': ' · '.join(t for t in (x.get('day'), x.get('time')) if t), 'href': lk[0] if lk else '', 'btn': (lk[2] if lk and len(lk) > 2 else 'Shop') if lk else '',
            'img': img, 'save': sv, 'note': note,
            'new': (not RESTOCK(x) and x.get('_sec') != 'sales' and (x.get('found') or x.get('date') or '')[:10] >= _NEWCUT), 'label': label}
_items = {'cal': [], 'new': [], 'sale': [], 'soon': [], 'back': []}
for t, L in sec:
    for x in [x for g in grouped(L, keep=(t in KEEP)) for x in g]:
        k = _KINDOF[t]
        if t == 'Today' and x.get('_sec') == 'sales': k = 'sale'
        if t in ('Today', 'New this week', 'Just dropped') and k == 'new' and not PROVEN(x):   # Dec 18 (B5): never render unproven as new
            sys.exit(f"BRAND WATCH REFUSED: {x['brand']} '{x['what'][:60]}' would show in {t} with no new_proof (scripts/watch/new_proof.py)")
        _items[k].append(idata(x, t))
# --- every image must load: fetch each URL now; a bad one drops that item to a text-only row ---
def _imgok(u):
    for _try in (1, 2):
        r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '-A', 'Mozilla/5.0', '--max-time', '25', '-w', '%{http_code} %{content_type} %{size_download}', u], capture_output=True, text=True).stdout.split(' ')
        if len(r) >= 3 and r[0] == '200' and r[1].lower().startswith('image/') and int(float(r[2])) >= 300: return 'ok'
        last = ' '.join(r).strip()
    return last or 'no answer'
_urls = sorted({i['img'] for L in _items.values() for i in L if i['img']})
with _cf.ThreadPoolExecutor(12) as _ex: _chk = dict(zip(_urls, _ex.map(_imgok, _urls)))
_dropped = []
for L in _items.values():
    for i in L:
        if i['img'] and _chk[i['img']] != 'ok': _dropped.append((i['brand'], i['head'][:50], _chk[i['img']], i['img'])); i['img'] = None
print(f'BRAND WATCH images: {len(_urls)} checked, {len(_urls) - len({u for _,_,_,u in _dropped})} load, {len({u for _,_,_,u in _dropped})} dropped to text-only')
for b_, h_, c_, u_ in _dropped: print(f'  IMAGE DROPPED (text-only row): {b_} | {h_} | {c_} | {u_}')
def _img(i, cls):
    return f'<div class="{cls}"><img src="{e(i["img"])}" alt="" width="84" height="84" loading="{'eager' if cls == 'bw2-im' else 'lazy'}" decoding="async" onerror="this.parentNode.remove()"></div>' if i['img'] else ''
def _row(i, k):
    meta = ''.join([('<span class="bw2-pill bw2-new">NEW</span>' if i['new'] and k == 'new' else ''), ('<span class="bw2-pill bw2-back">Back in stock</span>' if k == 'back' else ''),
                    (f'<span class="bw2-pill">{e(i["when"])}</span>' if i['when'] else ''), (f'<span class="bw2-pill bw2-pct">{e(i["save"])}</span>' if i['save'] else ''),
                    (f'<a class="bw2-go" href="{e(i["href"])}" target="_blank" rel="noopener">{e(i["btn"])}</a>' if i['href'] else '')])
    return (f'<article class="bw2-row" data-b="{i["slug"]}">{_img(i, "bw2-th")}<div class="bw2-tx"><div class="bw2-br">{e(i["brand"])}</div><div class="bw2-hd">{e(i["head"])}</div>'
            + (f'<p class="bw2-more">{e(i["rest"])}</p>' if i['rest'] else '') + (f'<p class="bw2-note">{e(i["note"])}</p>' if i['note'] else '')
            + f'<div class="bw2-meta">{meta}</div></div></article>')
def _ev(i):
    inner = (_img(i, 'bw2-im') + f'<div class="bw2-b"><span class="bw2-when">{e(i["when"])}</span><div class="bw2-br">{e(i["brand"])}</div><p>{e(i["what"])}</p></div>') if i['when'] else (_img(i, 'bw2-im') + f'<div class="bw2-b"><div class="bw2-br">{e(i["brand"])}</div><p>{e(i["what"])}</p></div>')
    inner = inner.replace('width="84" height="84"', 'width="232" height="145"')
    return f'<article class="bw2-ev" data-b="{i["slug"]}">' + (f'<a class="bw2-evl" href="{e(i["href"])}" target="_blank" rel="noopener">{inner}</a>' if i['href'] else f'<div class="bw2-evl">{inner}</div>') + '</article>'
_n = lambda k: len(_items[k])
_calhtml = (f'<section class="bw2-calw" id="calendar"><h2 class="bw2-h2">On the calendar this week</h2><div class="bw2-cal">{"".join(_ev(i) for i in _items["cal"])}</div></section>' if _items['cal'] else '')
_grp = ''.join(f'<section class="bw2-sec" id="{gid}" data-k="{k}">' + ''.join(f'<span id="{a}"></span>' for a in anchors) + f'<div class="bw2-sech">{lab} <span class="bw2-n">{_n(k)}</span></div><div class="bw2-rows">{"".join(_row(i, k) for i in _items[k])}</div></section>' for k, lab, gid, anchors in _GROUPS if _items[k])
_tabs = ''.join(f'<a class="bw2-tab{" on" if k == "all" else ""}" href="#{ {"all": "bw-main", "new": "new-this-week", "sale": "sales", "soon": "coming-soon", "back": "back-in-stock"}[k] }" data-k="{k}">{n}<span>{sum(_n(g) for g in ("new", "sale", "soon", "back")) if k == "all" else _n(k)}</span></a>' for k, n in _TABS)
# --- LATEST FROM OUR TOP BRANDS (Tiffany Dec 31 2026 1:55am + 2:00am "You've just kind of got to do it"): an always-on product feed under the
# news. The five newest listings at each of the top five stores, read from config/partner-products-snapshot.json (the partner watch's own
# store read, refreshed every run), so Oh My Mahjong is ALWAYS on this page and always in the brand filter, news or no news. Honest labels
# only: the date shown is the store's own publish date ("Listed Dec 14"), never "NEW" (a relisted 2024 product is not new; Dec 5 rule).
# Oh My Mahjong is listed once, first. Each brand name links to our code page for that brand. Section spec: site/livepatch/brand-watch/FEED.md
_FEED_BRANDS = [('Oh My Mahjong', 'www.ohmymahjong.com', '/oh-my-mahjong-discount-code'), ('Bam Bird Boutique', 'www.bambirdboutique.com', '/bam-bird-boutique-discount-code'),
                ('Miss Mahjong', 'missmahjong.com', '/miss-mahjong-discount-code'), ('My Fair Mahjong', 'myfairmahjong.com', '/my-fair-mahjong-discount-code'),
                ('Anders Ruff', 'shop.andersruff.com', '/anders-ruff-discount-code')]
_FEED_N = 6   # six fills the two-column grid evenly
_FEED_SKIP = re.compile(r'printable|digital|gift card|e-?gift|\bframe\b|builder|caddy|sample|replacement|sticker|\bcard\b|shipping|insurance|keepsake|loveshackfancy|\bLSF\b', re.I)   # LoveShackFancy items are left out: the code does not apply to them (Tiffany Dec 29: that note is 'a hit against our code')
_KLAB = {'tiles': 'Tile set', 'mat': 'Mat', 'rack': 'Racks', 'travel tiles': 'Travel tiles', 'travel mat': 'Travel mat'}
def _ftitle(t):
    t = re.sub(r'\s*\|\s*', ' · ', re.sub(r'\s+', ' ', re.sub(r'^\(?pre-?order\)?[\s:·-]*', '', t, flags=re.I))).strip(' ·')
    return t if any(c.islower() for c in t) else ' '.join(w if (w.isupper() and len(w) <= 3) or not w.isalpha() else w.capitalize() for w in t.split(' '))
def _fdate(iso):
    try: _d = datetime.date.fromisoformat(iso[:10]); return f'{_d:%b} {_d.day}' + (f', {_d.year}' if _d.year != _t.year else '')
    except Exception: return ''
_feed_items = []
for _fb, _fh, _fcp in _FEED_BRANDS:
    _P = SNAP.get(_fh) or {}
    _L = sorted(((pr.get('published') or '', hd, pr) for hd, pr in _P.items() if (pr.get('avail') or pr.get('pre')) and pr.get('img') and (pr.get('kind') or '') in _KLAB
                 and not _FEED_SKIP.search((pr.get('title') or '') + ' ' + hd) and not pr.get('collective')), key=lambda t: (t[0], t[1]), reverse=True)[:_FEED_N]
    for _pub, _hd, _pr in _L:
        _x = {'brand': _fb, 'what': _pr['title'], 'buy': f'https://{_fh}/products/{_hd}', 'partner': True, 'tag': {'tiles': 'tiles', 'mat': 'mat', 'rack': 'rack'}.get((_pr.get('kind') or '').replace('travel ', ''), '')}
        _lk, _ = shop(_x); _sv, _q = saving_pill(_fb) if (_lk and _lk[1]) else ('', '')
        _im = _pr['img'] + ('&' if '?' in _pr['img'] else '?') + 'width=240'
        _feed_items.append({'brand': _fb, 'slug': bslug(_fb), 'cp': _fcp, 'title': _ftitle(_pr['title']), 'kind': _KLAB[_pr['kind']], 'date': _fdate(_pub), 'href': _lk[0] if _lk else f'https://{_fh}/products/{_hd}',
                            'btn': (_lk[2] if _lk and len(_lk) > 2 else 'Shop'), 'img': _im, 'save': _sv, 'pre': bool((_pr.get('pre') and not _pr.get('avail')) or re.match(r'\(?pre-?order', _pr['title'], re.I))})
with _cf.ThreadPoolExecutor(12) as _ex: _fchk = dict(zip([i['img'] for i in _feed_items], _ex.map(_imgok, [i['img'] for i in _feed_items])))
_feed_items = [i for i in _feed_items if _fchk[i['img']] == 'ok']   # a product whose photo does not load is left out of the feed (no blank boxes)
def _frow(i):
    meta = ''.join([f'<span class="bw2-pill">{e(i["kind"])}</span>', ('<span class="bw2-pill">Pre-order</span>' if i['pre'] else ''), (f'<span class="bw2-pill">Listed {e(i["date"])}</span>' if i['date'] else ''),
                    (f'<span class="bw2-pill bw2-pct">{e(i["save"])}</span>' if i['save'] else ''), f'<a class="bw2-go" href="{e(i["href"])}" target="_blank" rel="noopener">{e(i["btn"])}</a>'])
    return (f'<article class="bw2-row bw2-frow" data-b="{i["slug"]}"><div class="bw2-th"><img src="{e(i["img"])}" alt="{e(i["brand"] + " " + i["title"])}" width="84" height="84" loading="lazy" decoding="async" onerror="this.parentNode.remove()"></div>'
            f'<div class="bw2-tx"><div class="bw2-br">{e(i["brand"])}</div><div class="bw2-hd">{e(i["title"])}</div><div class="bw2-meta">{meta}</div></div></article>')
_feedhtml = ''
if _feed_items:
    _fg = ''
    for _fb, _fh, _fcp in _FEED_BRANDS:
        _rows = [i for i in _feed_items if i['brand'] == _fb]
        if _rows: _fg += (f'<div class="bw2-fb" data-b="{bslug(_fb)}"><h3 class="bw2-fbh">{e(_fb)} <a href="{_fcp}">{e(_fb)} discount code: {e(bcode(_fb))}</a></h3>'
                          f'<div class="bw2-rows">{"".join(_frow(i) for i in _rows)}</div></div>')
    _feedhtml = ('<section class="bw2-feed" id="latest-from-top-brands"><h2 class="bw2-h2">Latest from our top brands</h2>'
                 f'<p class="bw2-feedp">The {_FEED_N} newest listings and restocks at each store, read from the stores every day. Code <b>MAHJMATCH</b> works on every item marked with a discount.</p>' + _fg + '</section>')
    print('BRAND WATCH feed:', {b: sum(1 for i in _feed_items if i['brand'] == b) for b, _, _ in _FEED_BRANDS})
# --- PARTNER BRAND CODES, SHORT LIST (Tiffany Dec 31 2026 2:07am: the code image "the same way that we show it on the discount code page",
# then "relisting the codes by name with each brand and what the exact discount code is under that image ... an abbreviated version").
# The list is config/brand-watch-codes.json (scripts/watch/brand_watch_codes.py: the live hub's own vetted line per brand, word for word).
# Each brand name links to our code page for that brand. The image is the hub's partner graphic (_CODES_IMG: change it when the hub's changes).
_CODES_IMG = 'https://images.squarespace-cdn.com/content/v1/69b1d01289d0f8016ee3d508/5dda627f-cd2c-4b6a-874c-af7b072996b3/Partner+Brands+Dec+9+2026.jpg'
_codeshtml = ''
# TIED TO THE HUB (Tiffany Dec 31 2:28am): every build re-reads the live codes hub first, so the list and the graphic can never be a step somebody forgot.
# If the hub cannot be read (429, timeout) the last good file is kept and the build goes on.
try:
    _r = subprocess.run([sys.executable, R + 'scripts/watch/brand_watch_codes.py'], capture_output=True, text=True, timeout=90)
    print('BRAND WATCH codes sync:', (_r.stdout.strip() or _r.stderr.strip())[:160])
except Exception as _x: print('BRAND WATCH codes sync: not run, last file kept:', str(_x)[:120])
try: _BCJ = json.load(open(R + 'config/brand-watch-codes.json')); _BC = _BCJ['brands']; _CODES_IMG = _BCJ.get('image') or _CODES_IMG
except Exception: _BC = []
if _BC:
    _li = ''.join(f'<li><a href="{e(b["url"])}"' + (' target="_blank" rel="noopener"' if b['url'].startswith('http') else '') + f'>{e(b["brand"])}</a><span>{e(b["phrase"])}</span></li>' for b in _BC)
    _cimg = (f'<img class="bw2-cimg" src="{_CODES_IMG}?format=1500w" alt="Mahj Matchmaker partner brands: mahjong discount code MAHJMATCH works at {len(_BC)} mahjong brands including Oh My Mahjong, Bam Bird Boutique, Miss Mahjong and My Fair Mahjong" width="1080" height="1350" loading="lazy" decoding="async" onerror="this.remove()">' if _imgok(_CODES_IMG + '?format=1500w') == 'ok' else '')
    _codeshtml = ('<section class="bw2-codes" id="partner-brand-codes"><h2 class="bw2-h2">Mahjong discount codes for every partner brand</h2>'
                  f'<p class="bw2-feedp">One code, <b>MAHJMATCH</b>, at {len(_BC)} mahjong brands. Each brand name opens its code page with what the code covers.</p>' + _cimg + f'<ul class="bw2-clist">{_li}</ul></section>')
    print('BRAND WATCH codes list:', len(_BC), 'brands; image', 'shown' if _cimg else 'LEFT OUT (did not load)')
_brands = sorted({(i['slug'], i['brand']) for L in _items.values() for i in L} | {(i['slug'], i['brand']) for i in _feed_items}, key=lambda t: t[1].lower().replace('the ', ''))
_opts = ''.join(f'<option value="{k}">{e(n)}</option>' for k, n in _brands)
block = (_style + f'\n<div class="bw" id="bw-top"><div class="bw-week">{e(d.get("week_label",""))}</div><h1>Partner Brand Watch</h1>\n'
         f'<p class="bw-updated">Last updated {e(stamp(d.get("updated")))}</p>\n'
         '<div class="bw2-code">Code <b>MAHJMATCH</b> saves 10% or more at checkout at brands like Oh My Mahjong, Bam Bird Boutique, My Fair Mahjong and many more. The saving is shown on each item. <a href="/mahjong-discount-codes">See every partner brand code</a>.</div>\n'
         + _calhtml + f'<div class="bw2-bar"><nav class="bw2-tabs" aria-label="Sections">{_tabs}</nav><label class="bw2-filter"><span>Filter by brand</span><select id="bw-brand"><option value="">All brands</option>{_opts}</select></label></div>'
         '<div id="bw-main">' + _grp + '</div>' + _feedhtml + _codeshtml + '</div>\n' + _script)
open(_BW + 'block-built.html', 'w').write(block)
print('block-built.html', len(block), 'bytes;', block.count('<article'), 'articles;', {k: _n(k) for k in _items}, len(_brands), 'brands in the filter')
# Nov 30 (Tiffany 12:37pm: "how do you not know what version is published and when it was last updated?"): the live /brand-watch page sat on
# its Nov 24 block for six days because every run built block-built.html and stopped there. Building now PUBLISHES by default (gate first);
# --no-publish only for a dry look.
if '--no-publish' not in sys.argv:
    open(_BW + 'block.html', 'w').write(block)
    import subprocess as _sp
    _r = _sp.run([sys.executable, R + 'scripts/site_brand_watch_publish.py'], capture_output=True, text=True)
    print(_r.stdout.strip()[-600:], _r.stderr.strip()[-300:])
    if 'PUBLISHED' not in _r.stdout: sys.exit('BRAND WATCH BUILT BUT NOT PUBLISHED: fix the gate failure above and run again')
