#!/usr/bin/env python3
"""Rolling-24h indexing slots (adapted from Main's stopgap). Reads docs/rebuild/ledger-indexing.md (or --ledger PATH).
Usage: indexing_slots.py [--at 'YYYY-MM-DD HH:MM'] [--reserve N] [--ledger PATH]  (ET)
--reserve N: can N more requests be made now? Exit 1 if not. Also flags CONTRADICTIONS: a REFUSED row while the
ledger showed a free slot at that moment (stop and report, never shrug off)."""
import re, sys, datetime as dt, zoneinfo, pathlib
LIMIT = 11
ET = zoneinfo.ZoneInfo("America/New_York")
a = sys.argv
def opt(k, d=None): return a[a.index(k)+1] if k in a else d
now = dt.datetime.strptime(opt("--at"), "%Y-%m-%d %H:%M") if "--at" in a else dt.datetime.now(ET).replace(tzinfo=None)
reserve = int(opt("--reserve", 0))
p = pathlib.Path(opt("--ledger") or pathlib.Path(__file__).resolve().parents[2]/"docs/rebuild/ledger-indexing.md")
rows = []
for line in p.read_text().splitlines():
    m = re.match(r"\|\s*(\d{4}-\d\d-\d\d \d\d:\d\d)(~?)\s*\|\s*(\S+)\s*\|\s*([^|]+)\|\s*(OK|REFUSED)\s*\|", line)
    if m: rows.append((dt.datetime.strptime(m[1], "%Y-%m-%d %H:%M"), m[3], m[4].strip(), m[5], bool(m[2])))
def inuse(t): return sorted(r for r in rows if r[3]=="OK" and t-dt.timedelta(hours=24) < r[0] <= t)
for r in rows:
    if r[3]=="REFUSED":
        n=len([x for x in inuse(r[0]) if x[0]<r[0]])
        if n < LIMIT: print(f"CONTRADICTION: {r[0]:%b %-d %H:%M} {r[1]} refused with only {n} of {LIMIT} in use per ledger. Stop and report.")
live = inuse(now); free = LIMIT-len(live)
print(f"Indexing slots at {now:%a %b %-d %-I:%M%p} ET: {len(live)} of {LIMIT} in use, {max(free,0)} free.")
for r in live:
    t=r[0]+dt.timedelta(hours=24, minutes=5 if r[4] else 1); print(f"  frees {t:%a %-I:%M%p}{' (approx)' if r[4] else ''}: {r[1]} ({r[2]})")
if free < max(reserve,1):
    k=max(reserve,1)-free; r=live[k-1]; t=r[0]+dt.timedelta(hours=24, minutes=5 if r[4] else 1)
    print(f"DO NOT REQUEST {max(reserve,1)}. Enough slots free at {t:%a %b %-d %-I:%M%p} ET."); sys.exit(1)
