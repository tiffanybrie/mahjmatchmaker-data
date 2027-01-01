#!/usr/bin/env python3
"""EVERY PARTNER vs THE LIVE FIND YOUR MAT-CH (Tiffany Dec 11 2026, after Mah Jongg Maven, a partner since Jan 23, was found missing
from the FYM brand grid by her: "Audit EVERY partner brand against the LIVE app, not against config lists ... A gap file nobody reads
is not a check.").

WHY THE OLD CHECK MISSED IT: scripts/checks/partner_coverage.py compares the store snapshot with config/fym-items-index.json (a config
list), the FYM harvest reads Shopify only, and the Maven gap line sat in config/partner-coverage-state.json with no owner and no alarm.

This reads, every run:
  PARTNERS  the live /mahjong-discount-codes page (schema ItemList) + config/partners-pipeline.json (origin/live), minus
            code-truth removed_brands
  LIVE APP  the live FYM build (fym-site-preview live.json -> pinned index, via git): visible tile sets / mats / racks per brand,
            and every product key (shown or hidden)
  STORE     config/partner-products-snapshot.json (origin/live; Shopify partner watch + scripts/watch/nonshopify_watch.py for
            WooCommerce / Squarespace): full-size tile sets (>= $150), mats, racks, in stock; missing = not in the live build at all
  RULES     config/curated-brands.json (big-catalog brands: Splash NO tile sets; Maven one per colour / clean photos; 10 per run),
            Mahjong Studios mats never, code-first HELD brands
Writes docs/rebuild/partner-fym-live.md (the table) and docs/rebuild/partner-fym-gaps.json (one row per gap, first_seen, owner, due).
ALARM (exit 1; front door line; the sweep makes ONE hq/now item + ONE push, per her Dec 11 order):
  - a partner with NOTHING in the live app (not in the brand grid)                       -> at once
  - a gap with no owner older than 48 hours, or an owned gap past its due date            -> at once
  - the live build, the codes page or the snapshot cannot be read                          -> at once (never a silent pass)
Owners: set "owner" + "due" on a row of partner-fym-gaps.json (the rebuild session or Main), never in a doc nobody reads.
Usage: partner_fym_live.py [--no-write] [--html codes.html]"""
import os, time, collections, datetime as dt, html, json, re, subprocess, sys, unicodedata
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import live_fym

R = live_fym.R
GAPS = R / 'docs/rebuild/partner-fym-gaps.json'
OUT = R / 'docs/rebuild/partner-fym-live.md'
NOW = dt.datetime.now(dt.timezone.utc)
norm0 = lambda t: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', t or '').encode('ascii', 'ignore').decode().lower()
                         .replace('&', 'and').replace('+', 'and').replace('mahjongg', 'mj').replace('mahjong', 'mj').replace('the', '').replace('co', ''))
UNOWNED_H = 48
_aw = lambda t: (lambda d: d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc))(dt.datetime.fromisoformat(t.replace('Z', '+00:00')))   # Dec 22: rows mix naive and aware dates
# same product filter as scripts/checks/partner_coverage.py (accessories, minis, bundles are not FYM products)
BAD = re.compile(r'travel|mini|solo|sample|gift card|e-?gift|bundle|replacement|single tile|blank|bag|case|pouch|sticker|preorder deposit|table ?cloth|table cover|tote|wall art|framed|kids|little mahj|odd lots|less than perfect|seconds|imperfect|rummi|rummy|book|tile pack|special order - the \w+ table', re.I)
_pkg = lambda t: re.sub(r"(with|&|and)\s+(a\s+)?(travel|carrying|storage)\s+(bag|case|pouch)", '', t, flags=re.I)


def codes_page(a):
    # Dec 25: one 30 s fetch failed twice in a day ("page not read") while the page was fine: 3 tries, 60 s each.
    m = None
    for _try in range(1 if '--html' in a else 4):   # waits 30/60/90 s: it runs right after the ledgers' burst of page reads
        src = open(a[a.index('--html') + 1]).read() if '--html' in a else subprocess.run(
            ['curl', '-s', '--max-time', '60', 'https://www.mahjmatchmaker.com/mahjong-discount-codes'], capture_output=True, text=True).stdout
        m = re.search(r'"@type": "ItemList".*?"itemListElement": (\[.*?\])\}', src, re.S)
        if m: break
        time.sleep(30 * (_try + 1))
    # Dec 28: inside proof_of_run the site still rate-limited all 4 tries (front_door's run minutes later read it). The partner list
    # changes rarely: use the last good read if it is under 24 h old, and say so; only with none does the audit fail.
    _cp = os.path.expanduser('~/.cache/mm/codes-page.html')
    if m and '--html' not in a:
        os.makedirs(os.path.dirname(_cp), exist_ok=True); open(_cp, 'w').write(src)
    elif not m and os.path.exists(_cp) and time.time() - os.path.getmtime(_cp) < 86400:
        m = re.search(r'"@type": "ItemList".*?"itemListElement": (\[.*?\])\}', open(_cp).read(), re.S)
        if m: print(f'NOTE: codes page rate-limited; used the read from {(time.time() - os.path.getmtime(_cp)) / 3600:.1f} h ago')
    if not m: raise RuntimeError('codes page: no ItemList (page not read)')
    return [x['name'].split(':')[0].strip() for x in json.loads(html.unescape(m.group(1)))]


def main(a):
    A = []
    try:
        page = codes_page(a)
        ct = json.loads(live_fym.live_branch_file('config/code-truth.json'))
        pipe = json.loads(live_fym.live_branch_file('config/partners-pipeline.json'))['brands']
        snap = json.loads(live_fym.live_branch_file('config/partner-products-snapshot.json'))
        nonshop = json.loads(live_fym.live_branch_file('config/non-shopify-partners.json'))['stores']
        cur = json.loads(live_fym.live_branch_file('config/curated-brands.json'))
        extra = json.loads(live_fym.live_branch_file('config/fym_extra_brands.json'))
        exc = json.loads(live_fym.live_branch_file('config/partner-coverage-excuse.json')).get('brands', {})
        D, lj = live_fym.live_D()
        # Dec 23: products the daily release held or rejected carry a written reason in these two files; they are accounted for,
        # not gaps (without this, 56 alarms were mostly 'pushers only' / 'no clean photo' / duplicates the release had already judged)
        _carry = json.loads(live_fym.live_branch_file('config/fym-auto-carry.json'))
        _dupes = json.loads(live_fym.live_branch_file('config/fym-auto-dupes.json'))
        _ig = json.loads(live_fym.live_branch_file('config/partner-mat-sweep-ignore.json'))
        _ex = {k.replace('www.', '', 1).lower() for k in list(_carry) + list(_dupes) + list(_ig.get('items', {})) if not k.startswith('_')}
        _sb = {re.sub(r'^(www\.|shop\.)', '', k): v.get('before', '') for k, v in (_ig.get('stores_before') or {}).items()}
        def _exc(d, h, x=None):
            dd = re.sub(r'^(www\.|shop\.)', '', d)
            if f"{dd}/{h}".lower() in _ex: return True
            # a store-wide cutoff in the sweep ignore list (her rule for that store): older products are out by rule
            return bool(_sb.get(dd)) and str((x or {}).get('published') or (x or {}).get('created') or '9999')[:10] < _sb[dd]
        globals()['_excused'] = _exc
    except Exception as e:
        print(f'PARTNER ALARM: the live partner audit could not run ({e}); partners vs Find Your Mat-ch is NOT being watched'); return 1
    al = {}
    for k, v in (ct.get('aliases') or {}).items():
        for x in v + [k]: al[norm0(x)] = norm0(k)
    N = lambda t: al.get(norm0(t), norm0(t))
    removed = {N(x) for x in ct.get('removed_brands', {})}
    partners = collections.OrderedDict()
    for b in page: partners.setdefault(N(b), {'brand': b, 'src': 'codes page'})
    for b in pipe:
        if b.get('approved'): partners.setdefault(N(b['brand']), {'brand': b['brand'], 'src': 'pipeline', 'store': b.get('store')})
    for k in list(partners):
        if k in removed: partners.pop(k)
    # live app per brand (normalised display brand name)
    T = D['tiles']
    live = collections.defaultdict(lambda: collections.Counter())
    hn = lambda k: k.replace('www.', '', 1) if k.startswith('www.') else k
    keys = {hn(k) for k in set(T) | set(D['mats']) | set(D.get('racks', {}))}
    # Jan 1: an item kept under an old key (e.g. ret:sorbet, a retired card brought back Dec 29 with the relaunch's link) counts
    # by the store listing it links to: its saved store link (u0) or the product inside a discount link's redirect.
    # Without this, OMM Sorbet showed as 'in the store, not in FYM' for weeks while the app sold it.
    from urllib.parse import urlsplit, unquote
    for _grp in (T, D['mats'], D.get('racks', {})):
        for _o in _grp.values():
            if not isinstance(_o, dict): continue
            for _u in (_o.get('u0'), _o.get('u')):
                if not _u: continue
                _sp = urlsplit(_u); _path = _sp.path
                if '/discount/' in _path and 'redirect=' in _sp.query: _path = unquote(_sp.query.split('redirect=', 1)[1].split('&', 1)[0])
                if '/products/' in _path: keys.add(hn(_sp.netloc.lower()) + '/' + _path.split('/products/', 1)[1].strip('/').split('/')[0])
    for s in D['sets']:
        if not (s.get('hid') or T.get(s['tile'], {}).get('hid')): live[N(s.get('maker'))]['tiles'] += 1
    for kind, coll in (('mats', D['mats']), ('racks', D.get('racks', {}))):
        for k, m in coll.items():
            if not m.get('hid'): live[N(m.get('bn') or m.get('b'))][kind] += 1
    # store per brand: snapshot domain whose vendor (or non-shopify brand) matches, else a domain used by the brand's live items
    dom_of = {}
    for d, items in snap.items():
        if not isinstance(items, dict) or not items: continue
        if d in nonshop: dom_of.setdefault(N(nonshop[d]['brand']), d); continue
        vend = collections.Counter(N(x.get('vendor')) for x in items.values() if x.get('vendor')).most_common(1)
        if vend: dom_of.setdefault(vend[0][0], d)
    for k, m in list(D['mats'].items()) + list(T.items()) + list(D.get('racks', {}).items()):
        h = k.split('/')[0]
        for h2 in (h, 'www.' + h, h.replace('www.', '', 1)):
            if h2 in snap: dom_of.setdefault(N(m.get('bn')), h2)
    for p in partners.values():
        if p.get('store'):
            for d in snap:
                if d.replace('www.', '') == p['store'].replace('www.', ''): dom_of.setdefault(N(p['brand']), d)
    curated = {N(k): v for k, v in (cur.get('brands', cur) if isinstance(cur, dict) else {}).items() if isinstance(v, dict)}
    xplat = {N(r[0]): (r[1], r[2]) for r in extra if isinstance(r, list)} if isinstance(extra, list) else {}
    today = NOW.date().isoformat()
    EX = {}
    for b, v in exc.items():
        for f, e in v.items():
            if isinstance(e, dict) and e.get('reason') and str(e.get('review_by', '0')) >= today:
                EX[(N(b), {'fym_mat': 'mats', 'fym_mats': 'mats', 'fym_tiles': 'tiles', 'fym_racks': 'racks', 'store': 'store', 'codes_page': 'page'}.get(f, f))] = e['reason']
    gaps = json.loads(GAPS.read_text()) if GAPS.exists() else {'_doc': '', 'gaps': {}}
    seen, rows = set(), []
    for k, p in partners.items():
        lv = live[k]
        d = dom_of.get(k)
        items = snap.get(d, {}) if d else {}
        st, miss, skipped = collections.Counter(), collections.Counter(), collections.Counter()
        missn = collections.defaultdict(list)   # Jan 1: name the missing items (she asked 'which OMM set is missing?' and the ledger had only counts)
        for h, x in items.items():
            kd = {'tiles': 'tiles', 'mat': 'mats', 'rack': 'racks'}.get(x.get('kind'))
            if not kd or not x.get('avail') or BAD.search(_pkg(x.get('title', '') + ' ' + h.replace('-', ' '))): continue
            if kd == 'tiles' and (x.get('min') or 0) < 150: continue
            if kd == 'mats' and k == N('Mahjong Studios'): continue
            st[kd] += 1
            if hn(f'{d}/{h}') not in keys:
                if _excused(d, h, x): skipped[kd] += 1   # Dec 23: held/rejected by the release with a written reason (carry/dupes)
                else: miss[kd] += 1; missn[kd].append(f"{x.get('title') or h} ({d}/products/{h})")
        plat = nonshop[d]['platform'] if d in nonshop else ('Shopify' if d else (xplat.get(k, (None, None))[1] or 'unknown'))
        reader = ('nonshopify_watch (' + nonshop[d]['method'] + ')') if d in nonshop else ('partner watch (Shopify)' if d else 'NONE: no job reads this store')
        rule = curated.get(k, {}).get('tile_rules') or curated.get(k, {}).get('rule') or ''
        notes = []
        na = EX.get((k, 'store'))
        for kd in ('tiles', 'mats', 'racks'):
            if miss[kd] and (EX.get((k, kd)) or na): notes.append(f'{miss[kd]} {kd} excused: ' + (EX.get((k, kd)) or na)[:70]); miss[kd] = 0
        if not sum(lv.values()) and na: notes.append('not in the app, excused: ' + na[:80])
        elif not sum(lv.values()): notes.append('NOT IN THE LIVE APP')
        if not d and not na: notes.append('store not read by any job')
        for kd in ('tiles', 'mats', 'racks'):
            if miss[kd]: notes.append(f'{miss[kd]} {kd} not in FYM' + (' (curated: her rules + pace)' if k in curated else ''))
        rows.append((p['brand'], lv, st, miss, plat, d or '-', reader, '; '.join(notes), (str(rule)[:60] + ('...' if len(str(rule)) > 60 else '')) if rule else ''))
        # gap rows
        for g in ([('missing', 'not in the live app at all')] if not sum(lv.values()) and not na else []) + \
                 ([('unread', 'no job reads the store')] if not d and not na else []) + \
                 [(f'miss-{kd}', f'{miss[kd]} {kd} in the store, not in FYM') for kd in ('tiles', 'mats', 'racks') if miss[kd]]:
            gid = f'{k}:{g[0]}'; seen.add(gid)
            row = gaps['gaps'].setdefault(gid, {'brand': p['brand'], 'first_seen': NOW.isoformat(timespec='minutes')})
            row['what'] = g[1]; row['last_seen'] = NOW.isoformat(timespec='minutes')
            if g[0].startswith('miss-'): row['items'] = sorted(missn[g[0][5:]])[:40]
            age = (NOW - _aw(row['first_seen'])).total_seconds() / 3600
            if g[0] == 'missing' and not row.get('owner'):
                A.append(f"PARTNER ALARM: {p['brand']} is a partner and has NOTHING in the live Find Your Mat-ch ({plat}; {reader}). No owner yet.")
            elif not row.get('owner') and age > UNOWNED_H:
                A.append(f"PARTNER ALARM: {p['brand']}: {g[1]}; unowned for {age:.0f}h (limit {UNOWNED_H}h).")
            elif row.get('due') and NOW > _aw(row['due']):
                A.append(f"PARTNER ALARM: {p['brand']}: {g[1]}; owner {row['owner']} is past due ({row['due']}).")
    for gid in list(gaps['gaps']):
        if gid not in seen: gaps['gaps'][gid]['closed'] = gaps['gaps'][gid].get('closed') or NOW.isoformat(timespec='minutes')
        elif 'closed' in gaps['gaps'][gid]: gaps['gaps'][gid].pop('closed')
    openg = [g for g in gaps['gaps'].values() if not g.get('closed')]
    print(f"PARTNERS vs LIVE FYM {lj.get('version')}: {len(partners)} partners; {sum(1 for r in rows if 'NOT IN THE LIVE APP' in r[7])} not in the app; "
          f"{len(openg)} open gaps ({sum(1 for g in openg if not g.get('owner'))} unowned); {len(A)} alarm(s)")
    for x in A: print(x)
    if '--no-write' not in a:
        gaps['_doc'] = ('Gaps between the partner list and the LIVE Find Your Mat-ch, written by scripts/rebuild/partner_fym_live.py every sweep. '
                        'Set owner + due on a row to own it; unowned > 48h or past due = HQ item + push.')
        GAPS.write_text(json.dumps(gaps, indent=1, ensure_ascii=False) + '\n')
        L = [f"# Partners vs the LIVE Find Your Mat-ch ({lj.get('version')}, {NOW:%Y-%m-%d %H:%M}Z; scripts/rebuild/partner_fym_live.py)", '',
             'Live = visible in the live build. Store = in stock in the store snapshot (tile sets >= $150, mats, racks; no travel). Missing = in the store, not in the live build at all (shown or hidden). Curated brands follow their rules, so a "missing" count there is the ceiling, not the target.', '',
             ('ALARMS:\n' + '\n'.join('- ' + x for x in A)) if A else 'No alarms.', '',
             '| Brand | Live tiles / mats / racks | Store tiles / mats / racks | Missing | Platform | Store read by | Flags | Rules |', '|---|---|---|---|---|---|---|---|']
        for b, lv, st, miss, plat, d, rd, notes, rule in sorted(rows, key=lambda r: (not r[7], r[0])):
            L.append(f"| {b} | {lv['tiles']} / {lv['mats']} / {lv['racks']} | {st['tiles']} / {st['mats']} / {st['racks']} | {miss['tiles']} / {miss['mats']} / {miss['racks']} | {plat} | {rd} | {notes or 'ok'} | {rule} |")
        OUT.write_text('\n'.join(L) + '\n')
    return 1 if A else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
