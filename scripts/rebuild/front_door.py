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
hub = (subprocess.run([sys.executable,str(R/"scripts/checks/hub_no_dates.py")],capture_output=True,text=True,cwd=R).stdout.strip().splitlines() or ["hub_no_dates: no output"])[0]
alb = (subprocess.run([sys.executable,str(R/"scripts/checks/album_no_dates_live.py")],capture_output=True,text=True,cwd=R).stdout.strip().splitlines() or ["album_no_dates_live: no output"])[0]
albg = (subprocess.run([sys.executable,str(R/"scripts/checks/album_builders_guarded.py")],capture_output=True,text=True,cwd=R).stdout.strip().splitlines() or ["ALBUM BUILDERS: no output"])[0]
omm = (subprocess.run([sys.executable,str(R/"scripts/checks/omm_dates_live.py")],capture_output=True,text=True,cwd=R).stdout.strip().splitlines() or ["omm_dates_live: no output"])[0]
gcov = (subprocess.run([sys.executable,str(R/"scripts/checks/google_checks_cover_partners.py")],capture_output=True,text=True,cwd=R).stdout.strip().splitlines() or ["google_checks_cover_partners: no output"])[0]
def money_line():
    try:
        rep = sorted((R/"docs/reports/google-revenue").glob("20*.md"))[-1]
        m = re.search(r"Money:\s*([A-Za-z]{3} [A-Za-z]{3} \d+) closed (\d+) orders / \$([\d,.]+)", rep.read_text())
        return f"Money: {m[1]} closed {m[2]} orders / ${m[3]} ({rep.name}); live numbers on HQ Now." if m else f"Money: no closed-day line in {rep.name}; live numbers on HQ Now."
    except Exception: return "Money: report not readable; live numbers on HQ Now."
L=[f"FRONT DOOR {dt.date.today()} (short; old one: python3 scripts/hooks/front_door_old.py)",
money_line(),
f"Jobs that did not produce output: {red[1]} of {red[2]} red (proof-of-run.md)." if red else "Proof of run: could not read.",
f"Albums: {len(fails)} launch-gate failure(s)" + (": "+"; ".join(f.strip() for f in fails[:3]) if fails else "") + f"; {len(unver)} steps unverified.",
f"Code pages: {len(rows)} live in the partner ledger; {len(nofaq)} without a FAQ date.",
f"Products: {prod[1] if prod else '?'} unfinished older than 24h (product ledger).",
slots.replace("Indexing slots at","Indexing:"),
"Codes list page: " + hub.replace("hub_no_dates: ",""),
"Album pages: " + alb.replace("album_no_dates_live: ","") + " | " + albg,
"Oh My Mahjong page dates: " + omm.replace("omm_dates_live: ",""),
"Every partner in a Google check group: " + gcov.replace("google_checks_cover_partners: ",""),
"Everything else lives in the ledgers, not here."]
if "--no-write" not in sys.argv: (R/"docs/rebuild/front-door-draft.md").write_text("\n".join(L)+"\n")
print("\n".join(L))
