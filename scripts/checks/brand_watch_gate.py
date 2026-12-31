#!/usr/bin/env python3
"""Brand Watch gate (Tiffany Nov 23 10:54pm-11:10pm: "You are not checking Duet's work"; "We have systems in place but they are failing").
Runs on every publish (scripts/site_brand_watch_publish.py refuses on FAIL) and on the front door. Catches the exact failures of Nov 23:
 [1] a note says 'no code / coming soon / not active' for a brand whose code is confirmed in config/code-truth.json (Spools, Averill)
 [2] a visible Coming soon item whose date has passed (Mint Nutcracker 'drops Sun 11/22')
 [3] an item hidden with a HOLD that has passed its reason more than 1 day ago (Mahj Mood Black Friday Week sat hidden while live)
 [4] a visible sale whose end date has passed (Splash 'through Mon 11/23')
 [5] a non-partner shown (Mahj Tile Haus), or a brand never to feature
 [6] --stores: partner store products (tiles/mats/racks) published in the last 10 days that the page never mentions (6 missed Nov 23)
usage: python3 scripts/checks/brand_watch_gate.py [--stores] [--front]"""
import json, re, sys, os, datetime, glob, subprocess, concurrent.futures as cf
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
d = json.load(open(R + 'config/brand-watch-curated.json')); ct = json.load(open(R + 'config/code-truth.json'))
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).date()
n = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower().replace('&', 'and').replace('tartán', 'tartan').replace('(image-only)', ''))
pct = {n(k): v for k, v in ct['pct'].items()}
terms = {n(k): v for k, v in (ct.get('terms') or {}).items() if isinstance(v, dict)}
def confirmed(b):
    k = n(b)
    for kk, v in pct.items():
        if kk and (kk == k or kk.startswith(k) or k.startswith(kk)):
            t = next((tv for tk, tv in terms.items() if tk == kk), {})
            return 'coming soon' not in str(t.get('status', '')).lower()
    return False
NONPARTNER = {n(x) for x in ['Mahj Tile Haus', 'Hutch & Nook', 'Mahjong Row & Co.', 'Yellow Mountain Imports', 'The Mahjong House', 'Cypress']}
fails, warns = [], []
MON = {m: i for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'], 1)}
def end_date(x):
    for k in ('ends',):
        v = str(x.get(k) or '')
        if re.match(r'\d{4}-\d\d-\d\d', v): return datetime.date.fromisoformat(v[:10])
    m = re.search(r'(?:through|to|until|ends?)\s+(?:[A-Za-z]{3}\s+)?(\d{1,2})/(\d{1,2})', str(x.get('time') or '') + ' ' + x.get('what', ''), re.I)
    if m:
        try: return datetime.date(TODAY.year, int(m.group(1)), int(m.group(2)))
        except ValueError: return None
    m = re.search(r'(?:through|until)\s+(?:[A-Z][a-z]{2}\s+)?([A-Z][a-z]{2})[a-z]*\s+(\d{1,2})', str(x.get('time') or '') + ' ' + x.get('what', ''))
    if m and m.group(1).lower()[:3] in MON:
        try: return datetime.date(TODAY.year, MON[m.group(1).lower()[:3]], int(m.group(2)))
        except ValueError: return None
    return None
for sec in ('this_week', 'coming_soon', 'just_dropped', 'sales'):
    for x in d[sec]:
        b = x.get('brand', ''); what = x.get('what', '')[:70]
        if x.get('hidden'):
            a = str(x.get('action') or '')
            if re.search(r'\bHOLD\b', a):
                f = (x.get('found') or x.get('date') or '')[:10]
                if f and (TODAY - datetime.date.fromisoformat(f)).days > 1: fails.append(f'[3] {b}: hidden on a HOLD since {f}, never released ("{a[:90]}"): unhide it or close the hold')
            continue
        if not x.get('partner'): continue   # the page only renders partner items (site_brand_watch.py P())
        if sec == 'sales' and not x.get('bf') and x.get('approved') is False: continue   # Dec 9: sales show without her yes
        note = (x.get('save_note') or '') + ' ' + what
        if confirmed(b) and re.search(r"no MAHJMATCH|MAHJMATCH (code )?(isn't|is not) (live|active)|code (isn't|is not) live|not (live|active) yet|code (is )?coming soon|no working code", note, re.I):
            fails.append(f'[1] {b}: note says there is no working code, but code-truth has it confirmed ({sec}: "{(x.get("save_note") or what)[:80]}")')
        if sec == 'coming_soon' and x.get('date') and x['date'] < TODAY.isoformat():
            fails.append(f'[2] {b}: Coming soon item dated {x["date"]} has passed: move it to Just dropped with what happened ("{what}")')
        # [2b] Nov 30 12:31pm (Tiffany: "You knew that the launch for Oasis tiles was today, but you did nothing to update Brand Watch"):
        # any visible item (not only Coming soon) still worded as a future launch, or marked SOON, after its launch time has passed.
        if sec in ('this_week', 'just_dropped', 'coming_soon') and x.get('date'):
            _due = x['date'][:10] < TODAY.isoformat()
            if x['date'][:10] == TODAY.isoformat():
                _m = re.search(r'(\d{1,2})(?::(\d\d))?\s*(am|pm)\s*(CT|ET)?', str(x.get('time') or '') + ' ' + x.get('what', ''), re.I)
                _due = True   # Tiffany 12:38pm: "If it's today's date, then it's launched" (unless a later time today is given)
                if _m:
                    _h = int(_m.group(1)) % 12 + (12 if _m.group(3).lower() == 'pm' else 0) + (1 if (_m.group(4) or 'CT').upper() == 'CT' else 0)
                    _now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
                    _due = (_now.hour, _now.minute) >= (_h, int(_m.group(2) or 0))
            if _due and (sec == 'coming_soon' or x.get('urgency') == 'SOON' or re.search(r'\b(launch(es)?|drops?|arriv(es|ing)|opens?|goes live)\s+(today|tomorrow|mon|tue|wed|thu|fri|sat|sun|\d)', x.get('what', ''), re.I)):
                fails.append(f'[2b] {b}: launch time {x["date"][:10]} {x.get("time") or ""} has passed but the item still reads as upcoming: reword it to out now ("{what}")')
        if sec == 'sales':
            e = end_date(x)
            if e and e < TODAY: fails.append(f'[4] {b}: sale ended {e}: hide it ("{what}")')
        if n(b) in NONPARTNER or any(n(b).startswith(k) for k in NONPARTNER if k): fails.append(f'[5] {b}: not a partner, must not be on Brand Watch ("{what}")')
if '--stores' in sys.argv:   # [6] = what scripts/watch/brand_watch_autoadd.py would still add (same rule, one place)
    r = subprocess.run([sys.executable, R + 'scripts/watch/brand_watch_autoadd.py', '--dry'], capture_output=True, text=True)
    for l in r.stdout.splitlines():
        if l.startswith('  + '): fails.append('[6] not on Brand Watch: ' + l[4:] + ' (run scripts/watch/brand_watch_autoadd.py)')
    age = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(json.load(open(R + 'docs/status/partner-launches.json'))['run_at'])).total_seconds() / 3600
    if age > 12: fails.append(f'[6] store read is {age:.0f}h old: run python3 scripts/watch/partner_launch_watch.py first')
if '--stores' in sys.argv:   # [6b] Nov 30 (Tiffany 12:44pm: Miss Mahjong's Black Friday was "all over their homepage" and not on Brand Watch,
    # "21 Black Friday deals... but we have over 45 partner brands"): every partner homepage is read; a sale banner there with no visible
    # sale/Black Friday card for that brand FAILS. Newsletter sign-up offers ("off your first order") are not sales.
    import urllib.request, html as _h
    sys.path.insert(0, R + 'scripts/watch'); import importlib; _plw = importlib.import_module('partner_launch_watch')
    _vis = {n(x['brand']) for x in d['sales'] + d['this_week'] + d['just_dropped'] + d['coming_soon'] if x.get('partner') and not x.get('hidden') and (x in d['sales'] or x.get('bf') or re.search(r'sale|% off|black friday|cyber', x.get('what', ''), re.I))}
    _SALE = re.compile(r'black friday|cyber monday|cyber week|\b\d{1,2}\s?% off (?:everything|sitewide|site wide|all)|sitewide|site wide sale|bogo|buy one|gift with purchase|biggest sale|holiday sale', re.I)
    def _home(dom):
        try:
            t = urllib.request.urlopen(urllib.request.Request('https://' + dom, headers={'User-Agent': 'curl/8.5.0'}), timeout=20).read().decode('utf-8', 'ignore')
        except Exception: return None
        t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S); t = _h.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
        return [t[max(0, m.start() - 60):m.end() + 80] for m in _SALE.finditer(t) if not re.search(r'first order|sign up|subscribe|welcome', t[max(0, m.start() - 60):m.end() + 80], re.I)]
    _BOK = json.load(open(R + 'config/brand-watch-banner-ok.json'))['brands']
    with cf.ThreadPoolExecutor(10) as ex:
        for (dom, b), hits in zip(_plw.STORES.items(), ex.map(_home, _plw.STORES.keys())):
            _ok = _BOK.get(b) or {}
            if hits and _ok and _ok.get('until', '') >= TODAY.isoformat(): hits = [h for h in hits if _ok['match'].lower() not in h.lower()]   # config/brand-watch-banner-ok.json (Dec 2: noise fix)
            if hits and n(b) not in _vis and not any(n(b).startswith(v) or v.startswith(n(b)) for v in _vis if v) and n(b) not in NONPARTNER and 'splash' not in n(b) and any(k and (k == n(b) or k.startswith(n(b)) or n(b).startswith(k)) for k in list(pct) + list(terms)):
                fails.append(f'[6b] {b}: their homepage shows a sale ("{hits[0].strip()[:110]}") and Brand Watch has no visible sale card for them')
if '--stores' in sys.argv or '--images' in sys.argv:   # [7] Nov 24 (Tiffany 10:45am: broken Sadie Jane photo on the live page). Brands (OMM)
    # RENAME their Shopify image files when a listing goes live; the old file then breaks in shoppers' browsers, though a cloud fetch and a
    # cloud headless Chrome still get it from cache (checked Nov 24: both said fine). So: every card photo on a Shopify CDN must be one of the
    # linked product's CURRENT images (/products/<handle>.json). This also catches the pre-launch photos that will break on launch day.
    import urllib.request
    B = open(R + 'site/livepatch/brand-watch/block.html').read()
    # Dec 7 2026: the redesigned block is one <article> per item; the photo is the first <img>, the product link the first products/ href in that article.
    cards = []
    for _a in B.split('<article')[1:]:
        _i = re.search(r'<img[^>]*src="(https://cdn\.shopify\.com/[^"]+)"', _a); _h = re.search(r'href="(https://[^"]*products[^"]+)"', _a)
        if _i and _h: cards.append((_i.group(1).replace('&amp;', '&'), _h.group(1).replace('&amp;', '&')))
    def chk(c):
        img, href = c; m = re.search(r'https://([^/]+)/(?:discount/[^?]+\?redirect=)?/?products/([^/?#"&]+)', href.replace('%2F', '/'))
        if not m: return None
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request(f'https://{m.group(1)}/products/{m.group(2)}.json', headers={'User-Agent': 'Mozilla/5.0'}), timeout=20))
        except Exception: return None
        cur = {i['src'].split('?')[0].rsplit('/', 1)[-1] for i in j['product'].get('images', [])}
        return None if not cur or img.split('?')[0].rsplit('/', 1)[-1] in cur else f'[7] card photo is not one of {m.group(2)}\'s current images (renamed files break in browsers): {img}'
    with cf.ThreadPoolExecutor(8) as ex:
        for r in ex.map(chk, set(cards)):
            if r: fails.append(r)
# [10] Dec 7 2026 (Tiffany: "some broken images... a continued problem on Brand Watch"; she approved the redesign on the condition that no item
# shows an empty picture box): every <img> in the block that is about to be published must be https, answer 200 as an image of real size, and sit
# in a picture box that has a photo in it. A background-image box, an empty src or a picture box with no <img> FAILS. (the loader's older
# 'article count' + 200-only check in site_brand_watch_publish.py stays as a second net.)
if '--stores' in sys.argv or '--images' in sys.argv or '--publish-check' in sys.argv:
    import html as _hh
    _B = open(R + 'site/livepatch/brand-watch/block.html').read()
    _srcs = [_hh.unescape(u) for u in re.findall(r'<img\b[^>]*?\bsrc="([^"]*)"', _B)]
    if re.search(r'<img\b(?![^>]*\bsrc=)', _B) or any(not u.strip() for u in _srcs): fails.append('[10] an <img> in the block has no src (empty picture box)')
    if re.search(r'background-image\s*:\s*url|class="(?:bw2-th|bw2-im)"\s*>\s*</div>|class="bw2-th"\s*style', _B): fails.append('[10] the block has a picture box with no photo inside (background-image or empty box): text-only rows must have no box at all')
    def _imgcheck(u):
        if not u.startswith('https://'): return 'not https'
        for _t in (1, 2):
            r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '-A', 'Mozilla/5.0', '--max-time', '25', '-w', '%{http_code} %{content_type} %{size_download}', u], capture_output=True, text=True).stdout.split(' ')
            if len(r) >= 3 and r[0] == '200' and r[1].lower().startswith('image/') and int(float(r[2])) >= 300: return 'ok'
            last = ' '.join(r).strip()
        return last or 'no answer'
    _us = sorted(set(u for u in _srcs if u.strip()))
    with cf.ThreadPoolExecutor(12) as _ex:
        for _u, _c in zip(_us, _ex.map(_imgcheck, _us)):
            if _c != 'ok': fails.append(f'[10] image does not load ({_c}): {_u[:140]}')
# [4b] Dec 2 (Tiffany 10:57am: Let's Be Besties Black Friday, and other Black Friday cards with "no end date given", still showing
# Wed Dec 2): a Black Friday card (bf, or 'Black Friday' in its text) is gone after Cyber Monday unless it states a later end date.
_cm = datetime.date(TODAY.year, 11, 30) + datetime.timedelta(days=(0 - datetime.date(TODAY.year, 11, 30).weekday()) % 7)   # Cyber Monday = Mon on/after Nov 30
for _sec in ('this_week', 'just_dropped', 'sales'):
    for _x in d[_sec]:
        if _x.get('hidden') or not _x.get('partner'): continue
        if (_x.get('bf') or re.search(r'black friday|cyber monday', _x.get('what', ''), re.I)) and TODAY > _cm and (not _x.get('ends') or str(_x.get('ends')) < TODAY.isoformat()):
            fails.append(f'[4b] {_x["brand"]}: Black Friday card still showing after Cyber Monday ({_x.get("what","")[:60]}): hide it')
# [9] Dec 2 (Tiffany 10:55am: Brand Watch said "Match it in Find Your Mat-ch" for Anders Ruff Something Blue tiles that were NOT in
# Find Your Mat-ch): a visible card may only point to Find Your Mat-ch when its product handle is in config/fym-items-index.json
# (written by scripts/swipe/fym_snapshot.py at every FYM publish).
try:
    _fi = json.load(open(R + 'config/fym-items-index.json')); _fh = set(_fi.get('mats', [])) | set(_fi.get('tiles', [])) | set(_fi.get('racks', []))
    for _sec in ('this_week', 'just_dropped', 'coming_soon', 'sales'):
        for _x in d[_sec]:
            if _x.get('hidden') or not _x.get('partner') or not re.search(r'find your mat-?ch', _x.get('what', ''), re.I): continue
            _m = re.search(r'products(?:%2F|/)([^/?#&%"\s]+)', (_x.get('buy') or '') + ' ' + (_x.get('url') or ''))
            if _m and _m.group(1) not in _fh:
                fails.append(f'[9] {_x["brand"]}: says Find Your Mat-ch but {_m.group(1)} is not in Find Your Mat-ch (add it to Find Your Mat-ch now; never fix this by removing the line: Tiffany Dec 2)')
except FileNotFoundError:
    fails.append('[9] config/fym-items-index.json missing: run scripts/swipe/fym_snapshot.py on the live FYM build')
# [8] Nov 30 (the public /brand-watch page sat on its Nov 24 11:06am block for six days while every partner-watch run updated only the
# curated file and the HQ copy): the published site block must not be more than 3 hours behind the curated list.
if '--publish-check' not in sys.argv:
    try:
        _lj = json.load(open(R + 'site/livepatch/brand-watch/live.json'))
        _pub = datetime.datetime.fromisoformat(_lj['published']).replace(tzinfo=None)
        _upd = datetime.datetime.fromisoformat(str(d.get('updated'))[:16])
        if (_upd - _pub).total_seconds() > 3 * 3600:
            fails.append(f'[8] the live /brand-watch page was last published {_lj["published"][:16]} but the list changed {d["updated"]}: run python3 scripts/site_brand_watch.py --publish-block && python3 scripts/site_brand_watch_publish.py')
    except Exception as _e: fails.append(f'[8] could not read live.json / updated: {_e}')
# [11] Dec 8 (Tiffany 12:38pm: "We should have pictures ... the Tigre de Tartan Scalamandre and the Virora racks ... not sure why they're
# leading without the pictures"): both cards came from an email / IG post and pointed at the brand's HOMEPAGE, so no product photo was looked
# for, while the products were already listed on the store. A visible partner card on the calendar (this_week / coming_soon, dated) with
# no img and a buy/url that is a bare homepage FAILS: point it at the product or collection page and use its photo.
for _sec in ('this_week', 'coming_soon'):
    for _x in d[_sec]:
        if _x.get('hidden') or not _x.get('partner') or _x.get('img') or not _x.get('date') or (_x.get('tag') or '') in ('event', 'teaser', 'giveaway', 'sale'): continue   # events have no product photo
        _u = (_x.get('buy') or _x.get('url') or '')
        if re.fullmatch(r'https?://[^/]+/?', _u):
            fails.append(f'[11] {_x["brand"]} ({_x.get("date")}): calendar card has no photo and links only to the homepage {_u}: find the product/collection page on their store and use its photo')
# [13] Dec 18 2026 (Tiffany 6:10am, Bespoke Dragon Periwinkle shown as NEW; errors B5): no item may sit in a New section without a
# recorded new_proof (store published date / the brand's own launch email / its own post), whoever wrote the line.
_c13 = (datetime.date.fromisoformat(TODAY.isoformat()) - datetime.timedelta(days=21)).isoformat()
for _sec in ('this_week', 'just_dropped'):
    for _x in d[_sec]:
        if _x.get('hidden') or _x.get('restock') or _x.get('force_new') or _x.get('new_proof'): continue
        if not (_x.get('new') or re.search(r'\bnew\b', _x.get('what', ''), re.I)): continue
        if ((_x.get('date') or _x.get('found') or '')[:10]) < _c13: continue
        if re.search(r'back in stock|\brestock', _x.get('what', ''), re.I): continue
        warns.append(f'[13] {_x["brand"]}: "{_x.get("what","")[:70]}" says new with no new_proof: the page leaves it out of New until scripts/watch/new_proof.py proves it')
# [15] Dec 18 2026 (errors B8: Maison Mahj launch with no photo; Mahj Mood racks shown with a photo that was mostly a mat): every LAUNCH
# row (calendar + New this week) in the built block has a photo; a photo cut from a story screenshot is flagged for a by-eye look
# until the item carries img_checked ("<who> <date>: shows <what>").
try:
    _B15 = open(R + 'site/livepatch/brand-watch/block.html').read()
    for _id in ('calendar', 'new-this-week'):
        _m = re.search(r'<section[^>]*id="%s"[^>]*>(.*?)</section>' % _id, _B15, re.S)
        for _a in re.findall(r'<article.*?</article>', _m.group(1) if _m else '', re.S):
            if '<img' not in _a: fails.append(f'[15] {_id}: launch row with no photo: "{" ".join(re.sub(r"<[^>]+>", " ", _a).split())[:90]}"')
except Exception as _e: fails.append(f'[15] could not read the built block: {_e}')
for _sec in ('this_week', 'just_dropped', 'coming_soon'):
    for _x in d[_sec]:
        if _x.get('hidden') or _x.get('img_checked'): continue
        # Dec 31 2026 (Tiffany 1:45am): Noli June's Aquarius teaser showed Soiree Sue, an old mat, because `img` was the store's
        # collection banner. A not-out-yet item never borrows a banner photo: use the brand's own photo of THIS item, or noimg: true.
        if _sec == 'coming_soon' and _x.get('partner') and '/collections/' in (_x.get('img') or ''):
            fails.append(f'[15] {_x["brand"]}: coming-soon photo is a store collection banner (an old product), not the new item: {_x.get("img")}')
        if re.search(r'/assets/launches/.*(story|screenshot|ig-)', _x.get('img') or '', re.I):
            warns.append(f'[15] {_x["brand"]}: photo is a story screenshot, look at it once and set img_checked: {_x.get("img")}')
if '--front' in sys.argv:
    if fails: print(f'BRAND WATCH GATE FAILS ({len(fails)}): fix in config/brand-watch-curated.json, rebuild, publish:'); [print('  - ' + f) for f in fails[:10]]
    sys.exit(0)
# [12] Dec 8 (Tiffany 12:54pm: "Let's Be Besties has way too many cards... they're not allowed to just take over the feed"; magnets; the
# My Fair bread teaser under the Panera launch): in the block, no brand has more than `cap` rows in New or Back in stock (rollup brands: one
# non-tile row), no magnet, and no "not yet available" row for a brand that has a newer launch row.
try:
    import json as _j
    _RU = _j.load(open(R + 'config/brand-watch-rollup.json')); _cap = _RU.get('cap', 3)
    _BB = open(R + 'site/livepatch/brand-watch/block.html').read()
    for _sid in ('new-this-week', 'back-in-stock'):
        _m = re.search(r'<section class="bw2-sec" id="' + _sid + r'".*?</section>', _BB, re.S)
        if not _m: continue
        _cnt = {}
        for _br in re.findall(r'class="bw2-br">([^<]*)', _m.group(0)): _cnt[_br] = _cnt.get(_br, 0) + 1
        for _br, _n in _cnt.items():
            if _n > _cap: fails.append(f'[12] {_br} has {_n} rows in {_sid} (most {_cap}): the builder cap did not run')
    if re.search(r'\bmagnets?\b', re.sub(r'<[^>]+>', ' ', _BB), re.I): fails.append('[12] a magnet is on Brand Watch (non-mahjong goods are never news)')
except FileNotFoundError: pass
# [13] (Tiffany Dec 9 11:26am screenshot: OMM Year of the Goat shown twice on the calendar) no visible item may repeat:
# same brand + same date + the same product words in two rows (across sections) fails.
_seen = {}
for _sec in ('this_week', 'just_dropped', 'coming_soon', 'sales'):
    for _x in d.get(_sec, []):
        if _x.get('hidden') or not _x.get('partner'): continue
        if (_x.get('date') or '')[:10] < (TODAY - datetime.timedelta(days=10)).isoformat(): continue   # only items the page still shows
        _t = re.sub(r'^(new|now|back in stock|restock(ed)?)\b[^:]*:\s*', '', (_x.get('what') or '').strip(), flags=re.I)
        _w = ' '.join(re.findall(r'[a-z0-9]+', _t.lower())[:4])
        _k = (n(_x['brand']), (_x.get('date') or '')[:10])
        for _o in _seen.get(_k, []):
            if _w and _w == _o[1]: fails.append(f'[13] {_x["brand"]} {_k[1]}: same item twice ({_o[0]} and {_sec}): "{(_x.get("what") or "")[:60]}"')
        _seen.setdefault(_k, []).append((_sec, _w))
for f in fails: print('FAIL ' + f)
for _w in warns: print('WARN ' + _w)
print('BRAND WATCH GATE: ' + ('PASS' if not fails else f'{len(fails)} FAIL'))
sys.exit(1 if fails else 0)
