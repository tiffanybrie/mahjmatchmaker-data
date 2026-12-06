#!/usr/bin/env python3
"""What do I work on next? Her direct asks first, oldest first (docs/HER-ASKS.md). Dec 5 2026, Tiffany: 'how did you stop for 37 hours?'
Finding: Main never stopped; ~25 wakes ran Dec 4-5, but each wake wrote the NEXT wake's to-do list freehand and Beaumont's kit fell off
it after 3 wakes. Now the list is not written from memory: every wake and every turn runs this and does line 1.
Exit 1 when any ask is older than 24 hours (front door / stop hook show it)."""
import os, re, sys, datetime
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
now = datetime.datetime.utcnow() - datetime.timedelta(hours=5)
rows = []
for l in open(os.path.join(R, 'docs/HER-ASKS.md'), encoding='utf-8'):
    m = re.match(r'- asked (\d{4}-\d\d-\d\d \d\d:\d\d) \| (.*)', l)
    if m: rows.append((datetime.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M'), m.group(2).strip()))
rows.sort()
if not rows: print('HER ASKS: none open. Next: docs/OVERDUE.md, soonest date first.'); sys.exit(0)
late = 0
print(f'HER ASKS: {len(rows)} open. DO LINE 1 NOW, before any other work:')
for i, (t, s) in enumerate(rows, 1):
    h = int((now - t).total_seconds() // 3600); late += h >= 24
    print(f' {i}. [{h}h old{" LATE" if h >= 24 else ""}] {s[:300]}')
sys.exit(1 if late else 0)
