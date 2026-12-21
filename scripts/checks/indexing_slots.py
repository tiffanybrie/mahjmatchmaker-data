#!/usr/bin/env python3
"""How many indexing requests are inside the rolling 24 hours, and when the next slot frees.
Reads docs/google/INDEXING-LEDGER.md. Usage: indexing_slots.py [--at 'YYYY-MM-DD HH:MM'] (ET) [--page <url about to be requested>]. Exit 2 = the last slot is the reserve; only --urgent (or OMM not yet requested today) may use it."""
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
# Dec 21 2026 RESERVE SLOT (Tiffany 1:55pm: "always leave a check open for us ... when we need to make an adjustment, we need to
# be able to"): the LAST slot of any rolling 24h is NEVER used by a sitting or routine work. Only an urgent fix she asks for (or the
# OMM code page when it has not been requested that ET day) may take it: pass --urgent. Pass --page <url> for every request.
OMM = "oh-my-mahjong-discount-code"
page = sys.argv[sys.argv.index("--page") + 1] if "--page" in sys.argv else ""
omm_today = any(OMM in r[1] and r[0].date() == now.date() for r in rows if r[3] == "OK")
urgent = "--urgent" in sys.argv or (OMM in page and not omm_today)
RESERVE = 2  # Dec 21 4:36pm: two held back, so one is still open after an urgent fix uses one
if 0 < free <= RESERVE and not urgent:
    print("RESERVE SLOT: the last 2 slots stay open for an urgent adjustment (Tiffany Dec 21). Stop here; the rest waits for the next sitting.")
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
