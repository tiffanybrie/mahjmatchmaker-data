#!/usr/bin/env python3
"""HQ data rules from Main's Dec 15 notes (docs/FOR-REBUILD.md 12:40am + 1:08am).
  D1  hq/now: every images[].url on any item starts with /_blob/ (an uploaded HQ asset). GitHub or other outside urls show a
      broken image on HQ (Tiffany Dec 15: "How it looks on Facebook" was broken).
  D2  money/<date>: every missing[] entry is {brand, count} (never text like "Brand (3 orders)").
  D3  money/<date>: a missing[] brand has a brands row, and its missing count is not more than that row's orders.
  D4  hq/social: every item dated in the last 7 days that is not posted carries preflight: "assets/social/<folder>", and
      `social_preflight.py --verify <folder>` says PASS (brief 2026-12-15: the Coquette reel reached HQ with an old cover,
      old cards, a retired mat and a facts-only caption). HQ Social writers: no preflight PASS, no item.
Usage: hq_data_rules.py --hq HQ_LIST --money MONEY_LIST   (db_list as_file outputs of collections hq and money)
       hq_data_rules.py            (no data: report the last status file; FAIL when it is missing or > 36h old)
Writes docs/status/hq-data-rules.json. Exit 1 on FAIL."""
import json, os, sys, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ST = os.path.join(ROOT, 'docs/status/hq-data-rules.json')
a = sys.argv[1:]; now = dt.datetime.now(dt.timezone.utc)
def load(f):
    D = {}
    for l in open(f):
        if '{' not in l: continue
        try: o = json.loads(l[l.find('{'):])
        except Exception: continue
        if 'id' in o: D[o['id']] = o.get('data') or {}
    return D
F, OK = [], []
if '--hq' in a and '--money' in a:
    H = load(a[a.index('--hq') + 1]); M = load(a[a.index('--money') + 1])
    n = 0
    for k, v in (H.get('now') or {}).items():
        if not isinstance(v, list): continue
        for c in v:
            if not isinstance(c, dict): continue
            for im in c.get('images') or []:
                u = str(im.get('url') if isinstance(im, dict) else im); n += 1
                if not u.startswith('/_blob/'): F.append(f"D1 hq/now {k} item {c.get('id') or c.get('nid')}: image url {u[:90]} is not an uploaded HQ asset (/_blob/...): upload_asset to HQ first")
    OK.append(f'D1 {n} hq/now image(s) checked')
    import subprocess as _sp, re as _re
    soc = (H.get('social') or {}).get('items') or []; n4 = 0
    for it in soc:
        if not isinstance(it, dict): continue
        try: d0 = dt.date.fromisoformat(str(it.get('date'))[:10])
        except Exception: continue
        if (now.date() - d0).days > 7 or _re.search(r'posted|done|archiv', str(it.get('stage') or ''), _re.I): continue
        n4 += 1; fo = it.get('preflight')
        if not fo: F.append(f"D4 hq/social item {(it.get('name') or '')[:60]!r}: no preflight folder; run scripts/checks/social_preflight.py assets/social/<folder> and set preflight on the item only after PASS"); continue
        r = _sp.run(['python3', os.path.join(ROOT, 'scripts/checks/social_preflight.py'), '--verify', os.path.join(ROOT, fo)], capture_output=True, text=True)
        if r.returncode: F.append(f"D4 hq/social item {(it.get('name') or '')[:60]!r}: {fo} has no current preflight PASS ({r.stdout.strip()[:120]})")
    OK.append(f'D4 {n4} open hq/social item(s) checked for a preflight PASS')
    days = sorted(M)[-14:]
    for day in days:
        d = M[day]; rows = {(b.get('brand') or '').lower(): b for b in d.get('brands') or []}
        for m in d.get('missing') or []:
            if not isinstance(m, dict): F.append(f"D2 money/{day}: missing[] has text {str(m)[:60]!r}; write {{'brand': ..., 'count': N}}"); continue
            r = rows.get((m.get('brand') or '').lower())
            if r is None: F.append(f"D3 money/{day}: {m.get('brand')} in missing[] but has no brands row")
            elif int(m.get('count') or 1) > int(r.get('orders') or 0): F.append(f"D3 money/{day}: {m.get('brand')} missing {m.get('count')} but the row has {r.get('orders')} order(s)")
    OK.append(f'D2/D3 money days checked: {days[0]} to {days[-1]}' if days else 'D2/D3 no money docs')
    json.dump({'at': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'fails': F, 'ok': OK}, open(ST, 'w'), indent=1)
else:
    try:
        s = json.load(open(ST)); age = (now - dt.datetime.fromisoformat(s['at'].replace('Z', '+00:00'))).total_seconds() / 3600
        F, OK = list(s['fails']), list(s['ok']) + [f'status from {s["at"]} ({age:.0f}h ago)']
        if age > 36: F.append(f'status {age:.0f}h old: the sweep has not re-run this check (needs --hq/--money dumps)')
    except Exception as e: F.append(f'no status file ({e.__class__.__name__}): run with --hq/--money dumps')
print('HQ DATA RULES: ' + ('FAIL' if F else 'PASS'))
for x in F: print('  FAIL ' + x)
for x in OK: print('  ok   ' + x)
sys.exit(1 if F else 0)
