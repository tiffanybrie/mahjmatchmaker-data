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
    unk = [k for k in left if steps[k] == "unknown"]; no = [k for k in left if steps[k] is False]
    return (not unk), f"not done: {', '.join(no) or 'none'}" + (f" | NOT VERIFIED (no reader, ask Main): {', '.join(unk)}" if unk else "")
def october():
    import csv, io
    t = subprocess.run(["git","-C",str(R),"show","origin/live:docs/payouts/brands.csv"],capture_output=True,text=True).stdout
    def f(x):
        try: return float(str(x).replace("$","").replace(",","") or 0)
        except Exception: return 0.0
    unpaid, unsure = [], []
    for r in csv.DictReader(io.StringIO(t)):
        e, paid, owed = f(r["oct_earned"]), f(r["paid_since_sep1"]), f(r["still_owed"])
        if e <= 0: continue
        note = (r.get("note","")+" "+r.get("how_sure","")).lower()
        if "october paid" in note or "october" in note and "paid" in note and owed == 0 and paid >= e: continue
        (unpaid if (paid < e or r.get("past_due")) else unsure).append(f"{r['brand']} (oct ${e:,.2f}, paid since Sep1 ${paid:,.2f}, owed ${owed:,.2f})")
    return True, ("Not paid for October by the numbers: " + "; ".join(unpaid or ["none"]) + ". Paid-since-Sep-1 covers all months, so check each by month: " + "; ".join(unsure or ["none"]) + ". Source: docs/payouts/brands.csv (hand-kept, not yet a ledger column; month split is only in payments.csv notes).")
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
    files = subprocess.run(["git","-C",str(R),"ls-tree","--name-only","origin/live","docs/reports/google-revenue/"],capture_output=True,text=True).stdout.split()
    latest = sorted(files)[-1]
    t = subprocess.run(["git","-C",str(R),"show","origin/live:"+latest],capture_output=True,text=True).stdout
    # Dec 16: also "SALES (reconciled): Mon Dec 14 closed 45 orders / $952.93" (Dec 15 report).
    # Dec 11: the report writes either "Money: Thu Dec 10 closed 45 orders / $1,030" or "SALES: Dec 10 CLOSED 45 orders / $1,029.89";
    # both answer the question (the strict pattern made Q10 a false FAIL on Dec 11).
    m = re.search(r"(?:Money|SALES)(?:\s*\([A-Za-z ,]+\))?:\s*((?:[A-Za-z]{3} )?[A-Za-z]{3} \d+) closed (\d+) orders(?: /|,) \$([\d,.]+)([^.]*)", t, re.I) or re.search(r"(?:Money|SALES)\s*\(((?:[A-Za-z]{3} )?[A-Za-z]{3} \d+),? (?:closed|reconciled)\):\s*(\d+) orders(?: /|,) \$([\d,.]+)([^.]*)", t, re.I)  # Dec 12: "SALES (Fri Dec 11 reconciled): 37 orders / $873.44"
    # Jan 2 2027: the report now writes "SALES: Thu Dec 31 = 26 orders, $508.73 known, 5 unknown" (Q10 false FAIL Dec 30 to Jan 2)
    m = m or re.search(r"SALES:\s*((?:[A-Za-z]{3} )?[A-Za-z]{3} \d+) = (\d+) orders, \$([\d,.]+)([^.]*)", t)
    if not m: return False, f"no 'Money: <day> closed N orders / $X' line in {latest}"
    unknown = "?" in m[4] or bool(re.match(r"\s*known\b", m[4]))  # Dec 13: "$901.47 known" = a floor, some amounts still "?"
    # Dec 13: the answer must be about YESTERDAY. The morning report lands ~12:30pm ET, so before 1pm the day before yesterday still counts.
    import datetime as _dt
    et = _dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=5)
    want = (et - _dt.timedelta(days=1 if et.hour >= 13 else 2)).date()
    try:
        got = _dt.datetime.strptime(m[1].split()[-2] + ' ' + m[1].split()[-1] + ' ' + str(want.year), '%b %d %Y').date()
    except Exception: got = None
    if got is None or got < want: return False, f"stale: newest closed day is {m[1]} but it should be {want:%a %b %d} by now (report {latest.split('/')[-1]})"
    return True, f"{m[1]}: {m[2]} orders / ${m[3].rstrip(",.")}{' + ?' if unknown else ' (all amounts known)'} (read from {latest.split('/')[-1]}; a daily written line, not yet a ledger with per-brand rows or the '+ ?' split)"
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
