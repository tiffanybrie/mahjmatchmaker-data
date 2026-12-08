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
def shop(x):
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
    return bool(_AUTO.search(x['what'])) and (age(pub) > 21 or age(c) > 21)   # hand-written lines carry `restock` themselves
RESTOCK = lambda x: bool(x.get('restock')) or OLDLISTING(x) or (not x.get('new') and bool(re.search(r'back in stock|restock|\bback\b|coming back', x['what'], re.I)))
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
# SALES (Tiffany Nov 11 11:37am): a sale usually replaces our code, so a sale shows ONLY on her yes (`approved: true`).
# Black Friday is a standing yes (too big to hide) and gets its own section at the very top; a huge sale (OMM warehouse) she
# approves with `big: true` leads too. "On sale now" read like "for sale": the section is just "Sale".
ALLS = d['sales'] + [x for x in d['coming_soon'] + d['this_week'] + d['just_dropped'] if x.get('bf')]
BF = [x for x in ALLS if x.get('bf')]
SALE = [x for x in d['sales'] if not x.get('bf') and x.get('approved') is True]
# TODAY (Tiffany Nov 30 12:47pm: "do we need a launching today section?... This is today's calendar... so they can plan their purchases
# and not get locked out"): every item whose date is today (launches, drops, reveals) and every sale that ends today leads the page.
_tdl = datetime.datetime.strptime(TODAY, '%Y-%m-%d').strftime('%a %-m/%-d')
def _istoday(x):
    if (x.get('date') or '')[:10] == TODAY and x.get('_sec') != 'sales' and not x.get('bf'): return True
    return (x.get('ends') or '')[:10] == TODAY or (((x.get('date') or '')[:10] == TODAY) and re.search(r'tonight|today only|ends today', (x.get('time') or '') + ' ' + x['what'], re.I))
TDY = [x for x in d['this_week'] + d['coming_soon'] + d['just_dropped'] + d['sales'] if _istoday(x) and (x.get('_sec') != 'sales' or x.get('bf') or x.get('approved') is True)]
launch = [x for x in launch if (x.get('date') or '')[:10] > TODAY]
_cut3 = (datetime.datetime.strptime(TODAY, '%Y-%m-%d') - datetime.timedelta(days=3)).strftime('%Y-%m-%d')
NEW3 = lambda x: not RESTOCK(x) and (x.get('new') or re.search(r'\bnew\b', x['what'], re.I)) and (x.get('found') or x.get('date') or '')[:10] >= _cut3 and not TEASER.search(x['what'].split(';')[0]) and x.get('_sec') != 'sales'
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
sec = [('On the calendar', uniq(P(sorted(CAL, key=lambda x: ((x.get('date') or '')[:10], TKEY(x)))))),
       ('Today', uniq(P(sorted([x for x in TDY if not RESTOCK(x)], key=lambda x: (BIG(x), 0 if x.get('_sec') != 'sales' else 1, IMPORTANCE(x)))))),
       ('New this week', uniq(P(sorted([x for x in d['just_dropped'] + d['this_week'] if NEW3(x)], key=lambda x: (BIG(x), IMPORTANCE(x), ''.join(chr(255 - ord(c)) for c in (x.get('found') or x.get('date') or ''))))))),
       ('Black Friday + Cyber Monday deals still on', uniq(P(BF))),
       ('Big sale', uniq(P(newest([x for x in SALE if x.get('big')])))),
       ('Coming this week', uniq(P(sorted(launch, key=lambda x: (BIG(x), x.get('date') or '', TKEY(x)))))),
       ('Just dropped', uniq(P(sorted([x for x in dropped if not x.get('bf') and not RESTOCK(x) and (x.get('found') or x.get('date') or '9') >= cut], key=lambda x: (IMPORTANCE(x)[:2], ''.join(chr(255 - ord(c)) for c in (x.get('found') or x.get('date') or ''))))))),
       ('Sale', uniq(P(newest([x for x in SALE if not x.get('big')])))),
       ('Coming soon', uniq(P(sorted([x for x in d['coming_soon'] if not x.get('bf') and not RESTOCK(x) and not ((x.get('date') or '9999') < TODAY and print('BRAND WATCH: past-dated Coming soon item skipped (move it to Just dropped): ' + x['brand'] + ' | ' + x['what'][:60], file=sys.stderr) is None)], key=lambda x: ((x.get('date') or '9999')[:10], 0 if re.search(r'this week|next week|tomorrow|early access|pre-?order', (x.get('time') or '') + ' ' + x['what'], re.I) else 1, HASIMG(x), KIND(x)))))),
       ('Back in stock', uniq(P(newest([x for x in d['this_week'] + d['just_dropped'] + d['coming_soon'] if RESTOCK(x) and not x.get('bf') and (x.get('found') or x.get('date') or '9') >= cut]))))]
_pend = [x['brand'] for x in d['sales'] if x.get('partner') and not x.get('hidden') and not x.get('bf') and x.get('approved') is None]
if _pend: print('BRAND WATCH: sales waiting on her yes (hidden until then): ' + ', '.join(_pend), file=sys.stderr)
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

# --- LIVE SKIN (Nov 21 2026; Tiffany Nov 20 9:10am "make the page load from the repo"): the same items in the design that is live
# on /brand-watch (Duet's Nov 20 design: chips, brand filter, 'Partner Brand Watch' title). Style + script are the live ones
# (site/livepatch/brand-watch/live-skin-style.html / live-skin-script.html). Output: block-built.html. It becomes block.html and is PUBLISHED on every build (Nov 30); --no-publish for a dry look.
_BW = R + 'site/livepatch/brand-watch/'
_style = open(_BW + 'live-skin-style.html').read(); _script = open(_BW + 'live-skin-script.html').read()
_sid = {'On the calendar': 'calendar', 'Back in stock': 'back-in-stock', 'Today': 'today', 'Coming this week': 'this-week', 'Black Friday + Cyber Monday deals still on': 'black-friday', 'Coming soon': 'coming-soon', 'Just dropped': 'just-dropped', 'This week': 'this-week', 'Sales': 'sales'}
_main = body[body.index('<div id="bw-main">') + len('<div id="bw-main">'):]
_secs = re.findall(r'<section class="bw-sec">.*?</section>', body, re.S)
_rest = body[body.index(_secs[-1]) + len(_secs[-1]):] if _secs else ''
_chips = []; _out = []
_order = ['On the calendar', 'Today', 'New this week', 'Black Friday + Cyber Monday deals still on', 'Big sale', 'Just dropped', 'Coming this week', 'Sale', 'Sales', 'This week', 'Coming soon', 'Back in stock']   # Nov 30: Today first (her calendar idea), then deals, just dropped, this week, sales, coming soon   # Tiffany Nov 11 10:04am order (launches, just dropped, sales, coming soon); Black Friday on top
def _h2(x): return html.unescape(re.search(r'<h2[^>]*>(.*?)</h2>', x, re.S).group(1))
for x in sorted(_secs, key=lambda x: _order.index(_h2(x)) if _h2(x) in _order else 99):
    name = _h2(x); sid = _sid.get(name) or re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
    _out.append(x.replace('<section class="bw-sec">', f'<section class="bw-sec" id="{sid}">', 1))
    _chips.append(f'<a class="bw-chip" href="#{sid}">{e(name.replace(" deals", ""))}<span>{x.count("<article")}</span></a>')
_brands = sorted({(m.group(1), html.unescape(m.group(2))) for m in re.finditer(r'<section class="bw-bpage" id="p-([^"]+)" hidden>.*?<h2 class="bw-bh">(.*?)</h2>', body, re.S)}, key=lambda t: t[1].lower().replace('the ', ''))
_opts = ''.join(f'<option value="{k}">{e(n)}</option>' for k, n in _brands)
block = (_style + f'\n<div class="bw" id="bw-top"><div class="bw-week">{e(d.get("week_label",""))}</div><h1>Partner Brand Watch</h1>\n'
         f'<p class="bw-updated">Last updated {e(stamp(d.get("updated")))}</p>\n'
         '<p class="bw-intro">News from our partner brands, all in one place: new tile sets, mats and racks, restocks and sales, updated through the day. Use code MAHJMATCH at checkout to save wherever a brand offers it.</p>\n'
         f'<div class="bw-tools"><nav class="bw-jump" aria-label="Jump to a section">{"".join(_chips)}</nav><label class="bw-filter"><span>Filter by brand</span><select id="bw-brand"><option value="">All brands</option>{_opts}</select></label></div>'
         '<div id="bw-main">' + ''.join(_out) + _rest + '</div>\n' + _script)
block = block.replace('<h2>Today</h2>', f'<h2>Today \u00b7 {_tdl}</h2>', 1)

# --- REDESIGN (Tiffany's yes Dec 7 2026 10:02am: "Definitely a big improvement... let's do it"; spec site/livepatch/brand-watch-redesign-dec07/README.md).
# Same items, same links, same rules; a calendar swipe row, tabs + brand filter, compact rows with pills, 6 rows per group then "Show all".
# Every row is plain HTML in the page (links + text for Google); the tabs / filter / More are a small script on top. --old-skin = the card layout.
if '--old-skin' not in sys.argv:
    import concurrent.futures as _cf, subprocess as _sub
    _KIND2 = {'On the calendar': 'soon', 'Coming this week': 'soon', 'Coming soon': 'soon', 'Today': 'new', 'New this week': 'new', 'Just dropped': 'new',
              'Black Friday + Cyber Monday deals still on': 'sale', 'Big sale': 'sale', 'Sale': 'sale', 'Back in stock': 'back'}
    def _pct(x):
        if x.get('nocode'): return ''
        k = _ckey(x['brand']); k2 = _ckey(_CTA.get(k, x['brand']))
        t = next((v for kk, v in (_CT.get('terms') or {}).items() if _ckey(kk) in (k, k2)), {}) or {}
        if t.get('code_visible') == 'image_only' or 'tigre' in k: return ''
        pct = t.get('pct') if t else None
        if pct is None: pct = next((v for kk, v in _CT['pct'].items() if _ckey(kk) in (k, k2) or _ckey(kk).startswith(k) or k.startswith(_ckey(kk))), None)
        if t.get('perk'): return 'Free shipping on tile sets' if 'shipping' in t['perk'] else t['perk'][:40]
        return (f'Save {pct}%' + (f' over ${t["min_order"]}' if t.get('min_order') else '')) if pct else ''
    def _split(w):
        m = re.match(r'(.+?[.!?])\s+(?=[A-Z0-9"“(])(.+)$', w.strip(), re.S)
        return (m.group(1), m.group(2)) if m and len(m.group(1)) >= 25 else (w.strip(), '')
    _items = []
    for _t, _L in sec:
        for _x in _L:
            if _x.get('hidden'): continue
            if _x.get('partner') and not _x.get('img') and COPYPAGE.search((_x.get('buy') or _x.get('url') or '').replace('%E2%84%A2', '')): continue   # line() already refused these above
            (_lk, _im) = shop(_x); _im = None if NOPHOTO(_x) else (_x.get('img') or _im or live_img(_x))
            if _im and not re.match(r'https://', _im): _im = REPOIMG(_im)
            _hd, _rs = _split(_x['what'])
            _items.append({'sec': _t, 'k': _KIND2.get(_t, 'new'), 'x': _x, 'lk': _lk, 'img': _im, 'head': _hd, 'rest': _rs,
                           'when': ' · '.join(t for t in (_x.get('day'), _x.get('time')) if t), 'pct': _pct(_x) if (_lk and _lk[1]) else '',
                           'new': not RESTOCK(_x) and _x.get('_sec') != 'sales' and (_x.get('found') or _x.get('date') or '')[:10] >= _NEWCUT,
                           'back': RESTOCK(_x)})
    # NO BROKEN OR BLANK IMAGES (her words Dec 7): fetch every photo at build; anything that does not answer 200 becomes a text-only row.
    def _ok(u):
        try: return _sub.run(['curl', '-s', '-L', '-o', '/dev/null', '-w', '%{http_code}', '--max-time', '20', '-A', 'Mozilla/5.0', '-r', '0-2047', u], capture_output=True, text=True).stdout.strip() in ('200', '206')
        except Exception: return False
    _urls = sorted({i['img'] for i in _items if i['img']})
    with _cf.ThreadPoolExecutor(12) as _ex: _good = dict(zip(_urls, _ex.map(_ok, _urls)))
    _dropped = [u for u in _urls if not _good[u]]
    for i in _items:
        if i['img'] and not _good[i['img']]: i['img'] = None
    if _dropped: print('BRAND WATCH: photos that did not load at build, shown as text-only rows:\n  ' + '\n  '.join(_dropped), file=sys.stderr)
    def _btn(i):
        if not i['lk']: return ''
        return f'<a class="bw2-go" href="{e(i["lk"][0])}" target="_blank" rel="noopener">{i["lk"][2] if len(i["lk"]) > 2 else "Shop"}</a>'
    def _pills(i, when=True):
        return ''.join([('<span class="bw2-pill bw2-new">New</span>' if i['new'] else ''), ('<span class="bw2-pill bw2-back">Back in stock</span>' if i['back'] else ''),
                        (f'<span class="bw2-pill">{e(i["when"])}</span>' if when and i['when'] else ''), (f'<span class="bw2-pill bw2-pct">{e(i["pct"])}</span>' if i['pct'] else '')])
    def _row(i):
        x = i['x']; im = f'<img class="bw-img bw2-th" src="{e(i["img"])}" alt="" loading="lazy">' if i['img'] else ''
        note = ('<p class="bw2-more">' + e(x['save_note']) + '</p>') if x.get('save_note') else ''
        more = (f'<p class="bw2-more">{e(i["rest"])}</p>' if i['rest'] else '') + note
        tog = '<button class="bw2-tog" type="button" hidden>More</button>' if more else ''
        return (f'<article class="bw2-row" data-k="{i["k"]}" data-b="{bslug(x["brand"])}">{im}<div class="bw2-tx"><div class="bw-brand">{e(clean(x["brand"]))}</div>'
                f'<p class="bw2-hd">{e(i["head"])}</p>{more}<div class="bw2-meta">{_pills(i)}{tog}{_btn(i)}</div></div></article>')
    def _ev(i):
        x = i['x']; im = f'<img class="bw2-evim" src="{e(i["img"])}" alt="" loading="lazy">' if i['img'] else ''
        tag = 'a' if i['lk'] else 'div'; href = f' href="{e(i["lk"][0])}" target="_blank" rel="noopener"' if i['lk'] else ''
        return f'<{tag} class="bw2-ev"{href}>{im}<div class="bw2-evb"><span class="bw2-when">{e(i["when"] or "This week")}</span><div class="bw-brand">{e(clean(x["brand"]))}</div><p>{e(i["head"])}</p>{('<span class="bw2-pill bw2-pct bw2-evp">' + e(i["pct"]) + '</span>') if i["pct"] else ''}</div></{tag}>'
    _cal = [i for i in _items if i['sec'] == 'On the calendar']   # the swipe row IS the calendar: these items are not repeated as rows below
    _items = [i for i in _items if i['sec'] != 'On the calendar']
    _order2 = ['On the calendar', 'Today', 'New this week', 'Black Friday + Cyber Monday deals still on', 'Big sale', 'Just dropped', 'Coming this week', 'Sale', 'Coming soon', 'Back in stock']
    _rows = ''
    for _t in _order2:
        _g = [i for i in _items if i['sec'] == _t]
        _g = sorted(_g, key=lambda i: i['x'].get('order', 50))   # stable; `order` on an item (default 50) still places it: a sale that replaces our code (order 90+) never leads
        if not _g: continue
        _id = _sid.get(_t) or re.sub(r'[^a-z0-9]+', '-', _t.lower()).strip('-')
        _title = (f'Today · {_tdl}' if _t == 'Today' else _t)
        _rows += f'<section class="bw2-grp" id="{_id}" data-k="{_g[0]["k"]}"><h2 class="bw2-sec">{e(_title)}</h2><div class="bw2-rows">' + ''.join(_row(i) for i in _g) + '</div></section>'
    _n = lambda k: sum(1 for i in _items if i['k'] == k)
    _tabs = ''.join(f'<button class="bw2-tab{" on" if k == "" else ""}" type="button" data-k="{k}">{lab}<span>{len(_items) if k == "" else _n(k)}</span></button>' for k, lab in (('', 'All'), ('new', 'New'), ('sale', 'Sales'), ('soon', 'Coming soon'), ('back', 'Back in stock')) if k == '' or _n(k))
    _bl = sorted({(bslug(i['x']['brand']), clean(i['x']['brand'])) for i in _items}, key=lambda t: t[1].lower().replace('the ', ''))
    _opts2 = ''.join(f'<option value="{k}">{e(n)}</option>' for k, n in _bl)
    _css = """<style>
.bw2{--bg:#fbf6ef;--card:#fff;--ink:#1d2b4f;--navy:#054689;--pink:#c8325f;--muted:#5a6b85;--line:#ecdfd2;--blush:#fdeef2;background:var(--bg);color:var(--ink);font:16px/1.45 Georgia,'Times New Roman',serif;max-width:920px;margin:0 auto;padding:18px 14px 60px;box-sizing:border-box}
#bw-root,#bw-top{display:block;width:100%;min-width:0}#bw-top.bw{max-width:none;padding:0;background:var(--bg,#fbf6ef)}
.bw2{width:100%}
.bw2 *{box-sizing:border-box}
.bw2 h1{font-size:30px;margin:2px 0 2px;color:var(--navy);font-style:italic}
.bw2 .bw-week{font:700 11px system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--pink)}
.bw2 .bw-updated{font:13px system-ui,sans-serif;color:var(--muted);margin:0 0 12px}
.bw2-code{background:var(--blush);border:1px solid #f3cdd8;border-radius:12px;padding:10px 14px;font:15px system-ui,sans-serif;margin:0 0 18px}.bw2-code b{color:var(--pink);letter-spacing:.06em}
.bw2 h2.bw2-h{font-size:20px;color:var(--navy);margin:22px 0 10px}
.bw2-cal{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;padding:2px 2px 12px;-webkit-overflow-scrolling:touch}
.bw2-ev{flex:0 0 232px;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;scroll-snap-align:start;text-decoration:none;color:inherit;display:flex;flex-direction:column}
.bw2-evim{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;background:#eadfd2}
.bw2-evb{padding:10px 12px 12px}.bw2-evb p{margin:4px 0 0;font-size:14.5px;line-height:1.35;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.bw2-evp{display:inline-block;margin-top:8px;font:600 12px system-ui,sans-serif}
.bw2-when{display:inline-block;background:var(--navy);color:#fff;font:700 12px system-ui,sans-serif;border-radius:999px;padding:3px 10px;margin-bottom:6px}
.bw2 .bw-brand{font:700 11px system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--pink)}
.bw2-bar{position:sticky;top:0;z-index:5;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);margin-top:8px}
.bw2-tabs{display:flex;gap:8px;overflow-x:auto;padding-bottom:2px}
.bw2-tab{flex:0 0 auto;border:1.5px solid var(--navy);color:var(--navy);background:#fff;border-radius:999px;padding:7px 13px;font:600 14px system-ui,sans-serif;cursor:pointer}
.bw2-tab.on{background:var(--navy);color:#fff}.bw2-tab span{opacity:.7;font-weight:500;margin-left:5px}
.bw2 select{margin-top:8px;width:100%;max-width:320px;padding:8px 10px;border-radius:10px;border:1px solid var(--line);font:15px system-ui,sans-serif;background:#fff;color:var(--ink)}
.bw2 h2.bw2-sec{font:700 12px system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:20px 0 4px;scroll-margin-top:110px}
.bw2-grp{scroll-margin-top:110px}
.bw2-row{display:flex;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px;margin:10px 0;align-items:flex-start;min-width:0}
.bw2-row .bw2-th{flex:0 0 84px;width:84px;height:84px;border-radius:10px;object-fit:cover;background:#eadfd2;aspect-ratio:auto}
.bw2-tx{flex:1;min-width:0}.bw2-hd{font-size:15.5px;line-height:1.35;margin:2px 0 4px;overflow-wrap:anywhere}
.bw2-more{font-size:14px;color:var(--muted);margin:0 0 6px;overflow-wrap:anywhere}
.bw2.js .bw2-more{display:none}.bw2.js .bw2-row.open .bw2-more{display:block}
.bw2-meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font:600 12px system-ui,sans-serif}
.bw2-pill{border-radius:999px;padding:3px 9px;background:#eef3fa;color:var(--navy)}.bw2-pill.bw2-new{background:var(--pink);color:#fff}.bw2-pill.bw2-pct{background:#e8f5ec;color:#1c6b3a}.bw2-pill.bw2-back{background:#fff4dc;color:#7a5200}
.bw2-go{margin-left:auto;background:var(--navy);color:#fff!important;text-decoration:none;border-radius:999px;padding:6px 14px;font:700 13px system-ui,sans-serif;white-space:nowrap}
.bw2-tog{background:none;border:0;color:var(--navy);font:600 13px system-ui,sans-serif;padding:0;cursor:pointer;text-decoration:underline}
.bw2-showmore{display:block;margin:12px auto;border:1.5px solid var(--navy);background:#fff;color:var(--navy);border-radius:999px;padding:9px 18px;font:700 14px system-ui,sans-serif;cursor:pointer}
.bw2 [hidden]{display:none!important}
@media(min-width:760px){.bw2-rows{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}}
</style>"""
    _js = """<script>(function(){var R=document.querySelector('#bw-top .bw2');if(!R)return;R.classList.add('js');var k='',b='',open={};
var tabs=R.querySelectorAll('.bw2-tab'),sel=document.getElementById('bw-brand'),grps=R.querySelectorAll('.bw2-grp');
R.querySelectorAll('.bw2-tog').forEach(function(t){t.hidden=false;t.addEventListener('click',function(){var r=t.closest('.bw2-row');r.classList.toggle('open');t.textContent=r.classList.contains('open')?'Less':'More'})});
function draw(){grps.forEach(function(g){var rows=g.querySelectorAll('.bw2-row'),n=0,shown=0,lim=(b||open[g.id])?1e9:6;
rows.forEach(function(r){var ok=(!k||r.getAttribute('data-k')===k)&&(!b||r.getAttribute('data-b')===b);if(ok){n++;r.hidden=n>lim;if(n<=lim)shown++}else r.hidden=true});
g.hidden=!n;var m=g.querySelector('.bw2-showmore');if(n>shown){if(!m){m=document.createElement('button');m.type='button';m.className='bw2-showmore';m.addEventListener('click',function(){open[g.id]=1;draw()});g.appendChild(m)}m.hidden=false;m.textContent='Show all '+n}else if(m)m.hidden=true})}
tabs.forEach(function(t){t.addEventListener('click',function(){k=t.getAttribute('data-k');tabs.forEach(function(o){o.classList.toggle('on',o===t)});draw()})});
if(sel)sel.addEventListener('change',function(){b=sel.value;draw()});
function hash(){var h=decodeURIComponent((location.hash||'').slice(1));if(!h)return;if(sel&&sel.querySelector('option[value="'+h+'"]')){sel.value=h;b=h;draw();R.scrollIntoView()}else{var e=document.getElementById(h);if(e){open[h]=1;draw();setTimeout(function(){e.scrollIntoView()},0)}}}
window.addEventListener('hashchange',hash);draw();hash()})();</script>"""
    block = (_style + _css + f'\n<div class="bw" id="bw-top"><div class="bw2"><div class="bw-week">{e(d.get("week_label",""))}</div><h1>Partner Brand Watch</h1>\n'
             f'<p class="bw-updated">Last updated {e(stamp(d.get("updated")))}</p>\n'
             '<div class="bw2-code">Code <b>MAHJMATCH</b> saves at our partner brands. The saving is shown on each item.</div>\n'
             + (f'<h2 class="bw2-h" id="calendar">On the calendar this week</h2><div class="bw2-cal">{"".join(_ev(i) for i in _cal)}</div>' if _cal else '')
             + f'<div class="bw2-bar"><div class="bw2-tabs">{_tabs}</div><label><select id="bw-brand" aria-label="Filter by brand"><option value="">All brands</option>{_opts2}</select></label></div>'
             + f'<div id="bw-main">{_rows}</div></div></div>\n' + _js)
    print('redesign block:', len(_items), 'rows;', len(_cal), 'on the calendar row;', len(_dropped), 'photos dropped to text-only')
open(_BW + 'block-built.html', 'w').write(block); print('block-built.html', len(block), 'bytes;', block.count('<article'), 'cards;', len(_brands), 'brands in the filter')
# Nov 30 (Tiffany 12:37pm: "how do you not know what version is published and when it was last updated?"): the live /brand-watch page sat on
# its Nov 24 block for six days because every run built block-built.html and stopped there. Building now PUBLISHES by default (gate first);
# --no-publish only for a dry look.
if '--no-publish' not in sys.argv:
    open(_BW + 'block.html', 'w').write(block)
    import subprocess as _sp
    _r = _sp.run([sys.executable, R + 'scripts/site_brand_watch_publish.py'], capture_output=True, text=True)
    print(_r.stdout.strip()[-600:], _r.stderr.strip()[-300:])
    if 'PUBLISHED' not in _r.stdout: sys.exit('BRAND WATCH BUILT BUT NOT PUBLISHED: fix the gate failure above and run again')
