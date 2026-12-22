#!/usr/bin/env python3
"""Proof-of-run table (step 6). For each job: did its output file get a commit within its window?
Reads only git history. Writes docs/rebuild/proof-of-run.md. Question 3 (is the output true) is a manual spot check, not yet automated.
Noise rule: if more than NOISE jobs are red, the table says the CHECK is broken, not the jobs.
Known-bad self test: python3 proof_of_run.py --selftest (a file with no history must come out RED)."""
import json, subprocess, sys, datetime as dt, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
NOISE = 6
# (job, ref, output path, window hours)
JOBS = [
 ("Daily rebuild run", "HEAD", "docs/rebuild/STATUS.md", 30),
 ("Live check (code pages)", "origin/live", "docs/status/live-check.json", 30),
 ("Brand Watch to HQ", "origin/live", "docs/status/brand-watch-hq.json", 30),
 ("Mahj watch", "origin/live", "docs/status/mahj-watch.json", 30),
 ("Partner launches status", "origin/live", "docs/status/partner-launches.json", 30),
 ("Indexing ledger (Main stopgap)", "origin/live", "docs/google/INDEXING-LEDGER.md", 30),
 ("Her asks list kept current", "origin/live", "docs/HER-ASKS.md", 72),
 ("FYM auto release (daily)", "origin/live", "docs/status/fym-auto.json", 30),
]
def last(ref, path):
    r = subprocess.run(["git","-C",str(ROOT),"log","-1","--format=%ct",ref,"--",path],capture_output=True,text=True)
    return int(r.stdout.strip()) if r.stdout.strip() else None
def run(jobs):
    now = dt.datetime.now(dt.timezone.utc); rows=[]
    for j,ref,p,w in jobs:
        t = last(ref,p)
        if t is None: rows.append((j,p,"no history","RED (no output ever)")); continue
        age = (now - dt.datetime.fromtimestamp(t,dt.timezone.utc)).total_seconds()/3600
        if j.startswith("Indexing ledger"):
            # Dec 16: the indexing sitting runs only on the 1st-10th and Mondays, 3:47pm ET (trig_01SsXN6bb2PkhD2VTYCDTEdL), so a plain 30h
            # window went RED every Wednesday with nothing due. Window = hours since the latest scheduled sitting + 6h grace.
            from zoneinfo import ZoneInfo
            et = now.astimezone(ZoneInfo("America/New_York")); d = et
            for _ in range(40):
                slot = d.replace(hour=15, minute=47, second=0, microsecond=0)
                if slot <= et and (slot.day <= 10 or slot.weekday() == 0): break
                d -= dt.timedelta(days=1)
            w = round((et - slot).total_seconds()/3600 + 6)
        rows.append((j,p,f"{age:.0f}h ago", "GREEN" if age<=w else f"RED (window {w}h)"))
    return rows
if "--selftest" in sys.argv:
    bad = run([("selftest","HEAD","does/not/exist.txt",1)])[0][3]
    print("selftest:", "PASS (bad input is red)" if bad.startswith("RED") else "FAIL (gate passed bad input)"); sys.exit(0 if bad.startswith("RED") else 1)
rows = run(JOBS)
# Dec 17: the daily FYM job may run without the artifacts connector; it then commits its page entry to docs/fym/page-pending/<version>/
# and its blocked reason to docs/status/fym-auto.json. Both stay RED here until the sweep posts them (RUNBOOK "No artifacts connector").
_pp = subprocess.run(["git","-C",str(ROOT),"ls-tree","--name-only","origin/live","docs/fym/page-pending/"],capture_output=True,text=True).stdout.split()
if _pp: rows.append(("FYM page entries waiting to post","docs/fym/page-pending/",f"{len(_pp)} waiting","RED (sweep posts them to What Went Into the App)"))
try:
    _st = json.loads(subprocess.run(["git","-C",str(ROOT),"show","origin/live:docs/status/fym-auto.json"],capture_output=True,text=True).stdout or "{}")
    if _st.get("blocked") and not _st.get("hq_told"): rows.append(("FYM run blocked, HQ not told","docs/status/fym-auto.json",str(_st.get("date","")),"RED ("+str(_st["blocked"])[:120]+")"))
except Exception: pass
# Dec 22: the walls backlog stalled 104h while backs_ledger printed "BACKS ALARM: cannot read the live build" into the front door
# for 3 days; no check counted it red. A watcher that cannot read, or that raises its stall alarm, is RED here.
for _nm, _sc in (("Walls backlog (Table view backs)", "backs_ledger.py"), ("Partners vs live app", "partner_fym_live.py")):
    try:
        _o = subprocess.run([sys.executable, str(ROOT/"scripts/rebuild"/_sc), "--no-write"], capture_output=True, text=True, timeout=900).stdout
    except Exception as _e: _o = f"ALARM: {_sc} did not run ({_e})"
    _al = [l for l in _o.splitlines() if "ALARM" in l]
    rows.append((_nm, "scripts/rebuild/" + _sc, f"{len(_al)} alarm(s)", ("RED (" + _al[0][:140] + ")") if _al else "GREEN"))
red=[r for r in rows if r[3].startswith("RED")]
out=[f"# Proof of run, {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC","",
"Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.","",
"| job | output | last change | status |","|---|---|---|---|"]+[f"| {a} | {b} | {c} | {d} |" for a,b,c,d in rows]+["",
f"Red: {len(red)} of {len(rows)}."+(" NOISE: more than %d red means this check is broken; fix it today."%NOISE if len(red)>NOISE else "")]
(ROOT/"docs/rebuild/proof-of-run.md").write_text("\n".join(out)+"\n"); print("\n".join(out))
