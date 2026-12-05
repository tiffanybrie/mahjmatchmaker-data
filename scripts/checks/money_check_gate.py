#!/usr/bin/env python3
"""Money check gate (Dec 5 2026, after Main called a 1-of-3 read a "catch-up" and the Dec 4 close-out ran 14 hours late unseen).
Usage: money_check_gate.py <money-doc.json> [--now ISO] [--closeout]
Reads one HQ money/<date> doc (ArtifactData/db export). FAILS (exit 1) when:
  - the newest checkLog entry does not name all three places (Marketplace, GoAffPro, tiffanybrie@ inbox / her screenshots);
  - lastCheck is more than 150 minutes old between 10:04am and 12:30am ET (runs are every 2 hours);
  - --closeout: the day is still partial or has orders with no amount ('missing' not empty).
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
if '--closeout' in a:
    if d.get('partial'): fails.append('day still marked partial')
    if d.get('missing'): fails.append('orders with no amount: ' + ', '.join(f"{m.get('brand')} x{m.get('orders')}" for m in d['missing']))
print('MONEY CHECK GATE ' + d.get('date', '?') + ': ' + ('PASS' if not fails else 'FAIL\n  ' + '\n  '.join(fails)))
sys.exit(1 if fails else 0)
