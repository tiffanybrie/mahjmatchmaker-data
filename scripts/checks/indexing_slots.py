#!/usr/bin/env python3
"""How many indexing requests are inside the rolling 24 hours, and when the next slot frees.
Reads docs/google/INDEXING-LEDGER.md. Usage: indexing_slots.py [--at 'YYYY-MM-DD HH:MM'] (ET) [--page <url about to be requested>]. Exit 2 = last slot held for the OMM code page."""
import re, sys, datetime as dt, zoneinfo, pathlib
LIMIT = 11
ET = zoneinfo.ZoneInfo("America/New_York")
now = dt.datetime.now(ET).replace(tzinfo=None)
if "--at" in sys.argv:
    now = dt.datetime.strptime(sys.argv[sys.argv.index("--at") + 1], "%Y-%m-%d %H:%M")
rows = []
for line in pathlib.Path(__file__).resolve().parents[2].joinpath("docs/google/INDEXING-LEDGER.md").read_text().splitlines():
    m = re.match(r"\|\s*(\d{4}-\d\d-\d\d \d\d:\d\d)(~?)\s*\|\s*(\S+)\s*\|\s*([^|]+)\|\s*(OK|REFUSED)\s*\|", line)
    if m:
        rows.append((dt.datetime.strptime(m[1], "%Y-%m-%d %H:%M"), m[3], m[4].strip(), m[5], bool(m[2])))
live = sorted(r for r in rows if r[3] == "OK" and now - dt.timedelta(hours=24) < r[0] <= now)
free = LIMIT - len(live)
print(f"Indexing slots at {now:%a %b %-d %-I:%M%p} ET: {len(live)} of {LIMIT} in use, {max(free,0)} free.")
for i, r in enumerate(live):
    t = r[0] + dt.timedelta(hours=24, minutes=5 if r[4] else 1)
    print(f"  frees {t:%a %-I:%M%p}{' (approx)' if r[4] else ''}: {r[1]} ({r[2]})")
# Dec 21 2026 (Tiffany 8:07am, "you didn't hold back a slot for Oh My Mahjong"): the LAST slot in any rolling 24h is held for the
# Oh My Mahjong code page until it has been requested that ET day. Pass --page <url> for the request you are about to make.
OMM = "oh-my-mahjong-discount-code"
page = sys.argv[sys.argv.index("--page") + 1] if "--page" in sys.argv else ""
omm_today = any(OMM in r[1] and r[0].date() == now.date() for r in rows if r[3] == "OK")
if free == 1 and not omm_today and OMM not in page:
    print("LAST SLOT HELD for https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code (not requested today). Request only that page with it.")
    sys.exit(2)
if free <= 0:
    t = live[0][0] + dt.timedelta(hours=24, minutes=5 if live[0][4] else 1)
    print(f"DO NOT REQUEST. Next slot: {t:%a %b %-d %-I:%M%p} ET.")
    sys.exit(1)

# Dec 8 2026: two sessions both submitted /faq in the same minute. Every run prints who the one submitter is.
try:
    import os
    print('SUBMITTER: ' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'google', 'INDEXING-OWNER.txt')).read().strip())
    print('If you are not that submitter: do NOT save pages or request indexing.')
except Exception as e:
    print('SUBMITTER: unknown (docs/google/INDEXING-OWNER.txt missing): stop and ask Main')
