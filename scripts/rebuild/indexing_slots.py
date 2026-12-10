#!/usr/bin/env python3
"""Default source: Main's live ledger (origin/live docs/google/INDEXING-LEDGER.md), falling back to the snapshot; --snapshot forces the snapshot.
Rolling-24h indexing slots (adapted from Main's stopgap). Reads docs/rebuild/ledger-indexing.md (or --ledger PATH).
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
import subprocess
def ledger_text():
    if opt("--ledger") or "--snapshot" in a: return p.read_text()
    r = subprocess.run(["git","-C",str(p.parents[2]),"show","origin/live:docs/google/INDEXING-LEDGER.md"],capture_output=True,text=True)
    return r.stdout if r.returncode==0 and r.stdout.strip() else p.read_text()
rows = []
for line in ledger_text().splitlines():
    m = re.match(r"\|\s*(\d{4}-\d\d-\d\d \d\d:\d\d)(~?)\s*\|\s*(\S+)\s*\|\s*([^|]+)\|\s*(OK|REFUSED)\s*\|", line)
    if m: rows.append((dt.datetime.strptime(m[1], "%Y-%m-%d %H:%M"), m[3], m[4].strip(), m[5], bool(m[2])))
# ONE OWNER (Tiffany Dec 7): only the indexing task submits. Main confirmed the change Dec 9 ~12:00 ET (ROUND 8);
# the four Dec 8 Main rows are history. Rows after Dec 9 12:00 by anyone else are a fault.
for r in rows:
    if r[0] >= dt.datetime(2026,12,9,12) and r[3]=="OK" and r[2].lower()!="indexing task":
        print(f"SECOND SUBMITTER: {r[0]:%b %-d %H:%M} {r[1]} requested by {r[2]}; only the indexing task may request.")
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
