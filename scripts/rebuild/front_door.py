#!/usr/bin/env python3
"""Short front door (step 6): about a dozen lines, one count per ledger. Writes docs/rebuild/front-door-draft.md.
Runs the other rebuild scripts and counts; detail stays in the ledgers. Not wired to any hook (that is a switch-over step)."""
import subprocess, re, pathlib, datetime as dt, sys
R = pathlib.Path(__file__).resolve().parents[2]; S = R/"scripts/rebuild"
def run(*a): return subprocess.run([sys.executable,str(S/a[0]),*a[1:]],capture_output=True,text=True,cwd=R)
gate = run("launch_gate.py"); g = gate.stdout
fails = [l for l in g.splitlines() if l.strip().startswith("FAIL")]
unver = [l for l in g.splitlines() if "UNVERIFIED" in l]
por = run("proof_of_run.py").stdout; red = re.search(r"Red: (\d+) of (\d+)", por)
prod = re.search(r"NUMBER: (\d+)", (R/"docs/rebuild/product-ledger-report.md").read_text())
part = (R/"docs/rebuild/ledger-partners.md").read_text()
rows = [l for l in part.splitlines() if l.startswith("| ") and "/" in l and "Brand" not in l]
nofaq = [l for l in rows if re.search(r"\|\s*-\s*\|\s*\w+\s*\|[^|]*\|$", l)]
slots = run("indexing_slots.py").stdout.splitlines()[0]
def money_line():
    # reads the LIVE branch (the rebuild checkout's own reports folder is days old: it showed Dec 4 on Dec 11)
    try:
        fs = subprocess.run(["git","-C",str(R),"ls-tree","--name-only","origin/live","docs/reports/google-revenue/"],capture_output=True,text=True).stdout.split()
        rep = sorted(f for f in fs if re.search(r"/20\d\d-\d\d-\d\d\.md$", f))[-1]
        t = subprocess.run(["git","-C",str(R),"show","origin/live:"+rep],capture_output=True,text=True).stdout
        m = re.search(r"(?:Money|SALES)(?:\s*\([A-Za-z ,]+\))?:\s*((?:[A-Za-z]{3} )?[A-Za-z]{3} \d+) closed (\d+) orders(?: /|,) \$([\d,.]+)([^.]*)", t, re.I) or re.search(r"(?:Money|SALES)\s*\(((?:[A-Za-z]{3} )?[A-Za-z]{3} \d+),? (?:closed|reconciled)\):\s*(\d+) orders(?: /|,) \$([\d,.]+)([^.]*)", t, re.I)  # Dec 12: "SALES (Fri Dec 11 reconciled): 37 orders / $873.44"
        n = rep.split("/")[-1]
        part = m and ("?" in m[4] or re.match(r"\s*known\b", m[4]))  # "$901.47 known" = floor, some amounts still "?"
        return f"Money: {m[1]} closed {m[2]} orders / ${m[3].rstrip(",.")}{' + ? (some amounts unknown)' if part else ''} ({n}); live numbers on HQ Now." if m else f"Money: no closed-day line in {n}; live numbers on HQ Now."
    except Exception: return "Money: report not readable; live numbers on HQ Now."
def approvals_line():
    # brief 2026-12-15 item 6: the sweep (this session holds the Gmail connector) runs the approval search when the live status is > 8h old
    try:
        import json
        st = json.loads(subprocess.run(["git","-C",str(R),"show","origin/live:docs/status/approval-sweep.json"],capture_output=True,text=True).stdout)
        age = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(st["searched_at"].replace("Z","+00:00"))).total_seconds()/3600
        head = f"Approvals: searched {age:.0f}h ago, {len(st.get('fails') or [])} not onboarded" + "".join("\n  " + f for f in st.get("fails") or [])
        if age > 8: head += ("\nAPPROVAL SEARCH DUE: Gmail search_threads (mahjmatchmaker@) query = `python3 scripts/checks/approval_sweep.py --query` on the live"
                             " branch; save threads to docs/money/approval-emails/<date>.json there, run approval_sweep.py on it, commit + push live.")
        return head
    except Exception as e: return f"APPROVAL SEARCH DUE: no readable docs/status/approval-sweep.json on live ({str(e)[:60]})"
L=[f"FRONT DOOR {dt.date.today()} (short; old one: python3 scripts/hooks/front_door_old.py)",
money_line(),
f"Jobs that did not produce output: {red[1]} of {red[2]} red (proof-of-run.md)." if red else "Proof of run: could not read.",
*[f"ALBUM ALARM: {f.split('FAIL',1)[1].strip()}" for f in fails if 'CAROUSEL MISSING' in f],
f"Albums: {len(fails)} launch-gate failure(s) across {len({f.split('FAIL',1)[1].split(':')[0].strip() for f in fails})} album(s): " + "; ".join(sorted({f.split('FAIL',1)[1].split(':')[0].strip() for f in fails})) + f"; {len(unver)} steps unverified.",
f"Code pages: {len(rows)} live in the partner ledger; {len(nofaq)} without a FAQ date.",
f"Products: {prod[1] if prod else '?'} unfinished older than 24h (product ledger).",
slots.replace("Indexing slots at","Indexing:"),
(lambda o: o[0] + ("\n" + "\n".join(o[1:]) if len(o) > 1 else ""))(run("partner_fym_live.py").stdout.strip().splitlines() or ["PARTNER ALARM: partner_fym_live.py did not run"]),
(lambda o: o[0] + ("\n" + "\n".join(o[1:]) if len(o) > 1 else ""))(run("backs_ledger.py").stdout.strip().splitlines() or ["BACKS ALARM: backs_ledger.py did not run"]),
"Google screenshots: " + (run("screenshot_check.py").stdout.strip().splitlines() or ["check did not run"])[0].replace("SCREENSHOTS ",""),
approvals_line(),
"Everything else lives in the ledgers, not here."]
if "--no-write" not in sys.argv: (R/"docs/rebuild/front-door-draft.md").write_text("\n".join(L)+"\n")
print("\n".join(L))
