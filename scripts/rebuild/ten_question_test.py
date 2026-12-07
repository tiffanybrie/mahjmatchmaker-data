#!/usr/bin/env python3
"""Step 8: ten questions Tiffany would ask, answered from the rebuild ledgers ALONE. Writes docs/rebuild/ten-question-test.md.
A question the ledgers cannot answer is a FAIL that names the missing column. Switch-over needs 10 of 10 (or Tiffany's written waiver per question)."""
import json, re, subprocess, sys, pathlib, datetime as dt
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"docs/rebuild"; S = R/"scripts/rebuild"
P = [x for x in json.load(open(D/"ledger-partners.json"))["rows"] if "verified_line" in x]; A = json.load(open(D/"ledger-albums.json"))["rows"]
def py(*a): return subprocess.run([sys.executable, str(S/a[0]), *a[1:]], capture_output=True, text=True, cwd=R).stdout
def parse(s):
    for f in ("%B %d, %Y", "%b %d, %Y"):
        try: return dt.datetime.strptime(s, f).date()
        except Exception: pass
Q = []
def q(text, fn):
    try: ok, ans = fn()
    except Exception as e: ok, ans = False, f"error: {e}"
    Q.append((text, ok, ans))
def averill():
    r = next(x for x in P if "averill" in x["brand"].lower())
    return True, f"page live={r['page_live_200']}, code on page={r['code_named_on_page']}, verified {r['verified_line']}"
def beaumont():
    r = next(x for x in A if x["album"] == "Beaumont"); steps = r["steps"]
    left = [k for k, v in steps.items() if v is not True]
    return (not [k for k in left if steps[k] == "unknown"]), f"not done / not verified: {', '.join(left)}"
def october():
    return False, "ledger has only 'last payout row' per brand, no month column: cannot say who is unpaid for October (missing: payout by month)"
def stale():
    old = [x["brand"] for x in P if (parse(x["verified_line"] or "") or dt.date(2000,1,1)) < dt.date.today()-dt.timedelta(days=7)]
    return True, f"{len(old)} pages verified more than 7 days ago: {', '.join(old[:8])}{'...' if len(old)>8 else ''}"
def nofaq():
    n = [x["brand"] for x in P if not x["faq_verified"]]
    return True, f"{len(n)} live pages without a FAQ date: {', '.join(n[:8])}{'...' if len(n)>8 else ''}"
def gate():
    out = py("launch_gate.py"); f = [l.strip() for l in out.splitlines() if l.strip().startswith("FAIL")]
    return True, "; ".join(f) if f else "no launch-gate failures"
def products():
    m = re.search(r"NUMBER: (\d+)", (D/"product-ledger-report.md").read_text()); return bool(m), f"{m[1]} unfinished older than 24h" if m else "no number"
def slots():
    return True, py("indexing_slots.py").splitlines()[0]
def jobs():
    m = re.search(r"Red: (\d+) of (\d+)", py("proof_of_run.py")); return bool(m), f"{m[1]} of {m[2]} tracked jobs red today"
def money():
    return False, "no money in the rebuild ledgers (orders vs dollars, with '+ ?'): spec-money-report.md is a spec, not built"
q("Is Averill's code live?", averill)
q("What is left on Beaumont?", beaumont)
q("Who has not been paid for October?", october)
q("Which code pages were last verified more than 7 days ago?", stale)
q("Which live code pages are missing the FAQ date?", nofaq)
q("Which albums are due or live but failing the launch gate?", gate)
q("How many unfinished products are older than 24 hours?", products)
q("Can I request indexing right now, and when is the next slot?", slots)
q("Which scheduled jobs did not produce output today?", jobs)
q("What did we earn yesterday, orders and dollars?", money)
n = sum(1 for _, ok, _ in Q if ok)
L = [f"# Ten-question test, {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC: {n} of 10 answered from the ledgers", ""]
for i, (t, ok, a) in enumerate(Q, 1): L.append(f"{i}. {'PASS' if ok else 'FAIL'}: {t}\n   {a}")
L += ["", "Switch-over needs 10 of 10. Each FAIL names the ledger column still to build."]
(D/"ten-question-test.md").write_text("\n".join(L)+"\n"); print("\n".join(L))
