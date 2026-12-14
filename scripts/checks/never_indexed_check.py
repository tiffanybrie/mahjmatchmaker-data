#!/usr/bin/env python3
"""NEVER SENT TO GOOGLE (Tiffany Dec 14 2026 5:44pm: "how do we have a brand that has a page that hasn't been indexed?
That should be an alarm somewhere." Averill's page went live Nov 19 and was never requested for 25 days.)
Reads every *-discount-code page in the live sitemap and FAILS for each one with no OK 'Request indexing' line in
docs/google/INDEXING-LEDGER.md and not on the INDEXING-RUN.md waiting list. A page on the waiting list longer than
2 days also FAILS ("waiting too long"). Run by the indexing sitting (step 0), the daily brain and the front door.
Usage: never_indexed_check.py   exit 1 on any alarm."""
import re, sys, os, urllib.request, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP=("mahjong-discount-codes","sunday-mahjong-discount-code")
UA={"User-Agent":"Mozilla/5.0 (Macintosh) Chrome/131"}
sm=urllib.request.urlopen(urllib.request.Request("https://www.mahjmatchmaker.com/sitemap.xml",headers=UA),timeout=30).read().decode()
pages=sorted({"/"+l.split(".com/")[1] for l in re.findall(r"<loc>(.*?)</loc>",sm) if "discount-code" in l and not any(l.endswith(s) for s in SKIP)})
led=open(os.path.join(ROOT,"docs/google/INDEXING-LEDGER.md")).read()
ok={m.group(2) for m in re.finditer(r"^\|\s*(2026-\S+)[^|]*\|\s*(\S+)\s*\|[^|]*\|\s*OK\s*\|",led,re.M)}
run=open(os.path.join(ROOT,"docs/google/INDEXING-RUN.md")).read()
wl=run.split("## Waiting list",1)[1] if "## Waiting list" in run else ""
today=datetime.date.today(); alarms=[]
for p in pages:
    if p in ok: continue
    line=next((l for l in wl.splitlines() if p in l),None)
    if not line: alarms.append(f"NEVER SENT TO GOOGLE: {p} is live, has no indexing request since the ledger began (Dec 3 2026) and is not on the waiting list"); continue
    m=re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\d{1,2}) (\d{4})",line)
    if m:
        d=datetime.datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}","%b %d %Y").date()
        if (today-d).days>2: alarms.append(f"WAITING TOO LONG: {p} on the waiting list since {d}, still no request")
for a in alarms: print(a)
print(f"never_indexed_check: {len(pages)} code pages, {len(alarms)} alarm(s)")
sys.exit(1 if alarms else 0)
