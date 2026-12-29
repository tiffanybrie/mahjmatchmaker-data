#!/usr/bin/env python3
"""What do I work on next? Her direct asks first, oldest first (docs/HER-ASKS.md). Dec 5 2026, Tiffany: 'how did you stop for 37 hours?'
Finding: Main never stopped; ~25 wakes ran Dec 4-5, but each wake wrote the NEXT wake's to-do list freehand and Beaumont's kit fell off
it after 3 wakes. Now the list is not written from memory: every wake and every turn runs this and does line 1.
Exit 1 when any ask is older than 24 hours (front door / stop hook show it)."""
import os, re, sys, datetime
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) - datetime.timedelta(hours=5)
rows, waiting, bad = [], [], []
for l in open(os.path.join(R, 'docs/HER-ASKS.md'), encoding='utf-8'):
    # Dec 28 2026: only 'asked YYYY-MM-DD HH:MM |' was read, so 20+ asks written as '12:52pm', '[Dec 7 00:11]' or without 'asked' were never listed.
    if not l.startswith('- ') or l.startswith('- DONE'): continue
    m = re.match(r'- (?:asked )?(\d{4}-\d\d-\d\d)[ ~]*(?:(\d{1,2}):(\d\d))?[-:0-9]*(am|pm)?[^|]*?\|(.*)', l)
    if not m: bad.append(l.strip()); continue
    h, mi = int(m.group(2) or 0), int(m.group(3) or 0)
    if m.group(4): h = h % 12 + (12 if m.group(4) == 'pm' else 0)
    t, s = datetime.datetime.strptime(m.group(1), '%Y-%m-%d') + datetime.timedelta(hours=h, minutes=mi), m.group(5).strip()
    (waiting if 'BLOCKED:' in s else rows).append((t, s))
rows.sort()
for b in bad: print('UNREADABLE LINE, rewrite as `- asked YYYY-MM-DD HH:MM | ...`: ' + b[:160])
for t, s in sorted(waiting): print(' BLOCKED (skip): ' + s[:110] + ' ... ' + s[s.index('BLOCKED:'):][:160])
if not rows and bad: sys.exit(1)
if not rows: print('HER ASKS: none open. Next: docs/OVERDUE.md, soonest date first.'); sys.exit(0)
late = 0
print(f'HER ASKS: {len(rows)} open. DO LINE 1 NOW, before any other work:')
for i, (t, s) in enumerate(rows, 1):
    h = int((now - t).total_seconds() // 3600); late += h >= 24
    print(f' {i}. [{h}h old{" LATE" if h >= 24 else ""}] {s[:300]}')
sys.exit(1 if late else 0)
