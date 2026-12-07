#!/usr/bin/env python3
"""Money check gate (Dec 5 2026, after Main called a 1-of-3 read a "catch-up" and the Dec 4 close-out ran 14 hours late unseen).
Usage: money_check_gate.py <money-doc.json> [--now ISO] [--closeout]
Reads one HQ money/<date> doc (ArtifactData/db export). FAILS (exit 1) when:
  - the newest checkLog entry does not name all three places (Marketplace, GoAffPro, tiffanybrie@ inbox / her screenshots);
  - lastCheck is more than 150 minutes old between 10:04am and 12:30am ET (runs are every 2 hours);
  - --closeout: the day is still partial or has orders with no amount ('missing' not empty).
  - ALWAYS (Dec 5 8:32pm, after HQ showed Bam Bird as 5 orders / $33.30 / $6.66 per order with 4 amounts unknown and no ask for her screenshots): every missing[] brand's row must carry unknown=<orders missing> so HQ shows '+N?' and a true per-order; and with --hq-now <hq/now.json>, a missing[] brand needs an open ask (ten or vip) naming it.
A run or chat may say "money checked / closed" only when this prints PASS."""
import json, sys, datetime as dt
a = sys.argv; d = json.load(open(a[1])); d = d.get('data', d)
now = dt.datetime.fromisoformat(a[a.index('--now') + 1].replace('Z', '+00:00')) if '--now' in a else dt.datetime.now(dt.timezone.utc)
fails = []
log = d.get('checkLog') or []
if not log: fails.append('no checkLog entry at all')
else:
    last = max(log, key=lambda x: x.get('at', '')); t = (last.get('read') or '').lower()
    miss = [n for n, keys in (('UpPromote Marketplace', ['marketplace']), ('GoAffPro', ['goaffpro']), ('tiffanybrie@ inbox / her screenshots', ['tiffanybrie', 'inbox', 'screenshot'])) if not any(k in t for k in keys)]
    if miss: fails.append(f"newest check ({last.get('at')}, {last.get('by')}) did not read: {', '.join(miss)}")
lc = d.get('lastCheck')
if lc:
    age = (now - dt.datetime.fromisoformat(lc.replace('Z', '+00:00'))).total_seconds() / 60
    et = now - dt.timedelta(hours=5); mins = et.hour * 60 + et.minute
    if d.get('date') == et.date().isoformat() and (mins >= 10 * 60 + 4 or mins <= 30) and age > 150: fails.append(f'last check is {age:.0f} minutes old (runs are every 2 hours): a run was missed')
else: fails.append('no lastCheck')
rows = {(b.get('brand') or ''): b for b in (d.get('brands') or [])}
for m in d.get('missing') or []:
    r = rows.get(m.get('brand'))
    if r is None: fails.append(f"{m.get('brand')}: in missing[] but has no brands row")
    elif r.get('commission') is not None and r.get('commission') != '' and not r.get('unknown'): fails.append(f"{m.get('brand')}: row shows a commission total for {r.get('orders')} orders but unknown is not set (HQ would show a false per-order); set unknown={m.get('orders')}")
# Dec 7 2026 (Tiffany 1:34am: "I shouldn't have to pull in Mini Mahjer, it is readable thru my ShopMy but this request never seems to take"):
# brands whose amounts are on shopmy.us/payouts are NEVER left as '?' and never asked of her. Read ShopMy payouts instead.
SHOPMY_READABLE = ('mini mahjer',)
for m in d.get('missing') or []:
    if (m.get('brand') or '').lower() in SHOPMY_READABLE: fails.append(f"{m.get('brand')}: amount left as ? but it is on shopmy.us/payouts (her ShopMy, signed in in her Chrome). Read it there; never ask her for a screenshot")
if '--hq-now' in a:
    n = json.load(open(a[a.index('--hq-now') + 1])); n = n.get('data', n)
    asks = json.dumps((n.get('ten') or []) + (n.get('vip') or [])).lower()
    for m in d.get('missing') or []:
        if (m.get('brand') or '').split()[0].lower() not in asks: fails.append(f"{m.get('brand')}: orders with no amount but no ask on hq/now ten/vip")
if '--closeout' in a:
    if d.get('partial'): fails.append('day still marked partial')
    if d.get('missing'): fails.append('orders with no amount: ' + ', '.join(f"{m.get('brand')} x{m.get('orders')}" for m in d['missing']))
print('MONEY CHECK GATE ' + d.get('date', '?') + ': ' + ('PASS' if not fails else 'FAIL\n  ' + '\n  '.join(fails)))
sys.exit(1 if fails else 0)
