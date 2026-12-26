#!/usr/bin/env python3
"""Three registers that stop 'blocked and nobody picks it up' (Main's a, b, c, Dec 7 7:20pm). Stores: docs/rebuild/registers/*.json
 blocked.json   rows: {id, what, since, unblock, who_can, owner_type: 'tiffany'|'claude', cleared}
 handoffs.json  rows: {id, from, to, task, artifact: {kind: 'git_file'|'git_commit_msg'|'hq_doc'|'manual', ref, branch}, due, received}
 questions.json rows: {id, text, asked_at, where_shown, gate, answered}
Usage: registers.py check | add-blocked ... | selftest.  Alarms (printed, exit 1):
 BLOCKED   a row Tiffany-only older than 3h not marked on hq/now (shown=true), a row Claude can clear older than 0h (line 1 of next turn)
 HANDOFF   due time passed and the artifact is not found (git artifacts are checked here; hq_doc/manual need a reader from Main and print UNCHECKED, never OK)
 QUESTION  a gate names a question id that is missing or has no asked_at/where_shown ('question not asked'); unanswered > 24h
Nothing here routes anything through Tiffany: alarms go to the front door and hq/now."""
import json, sys, subprocess, pathlib, datetime as dt
R = pathlib.Path(__file__).resolve().parents[2]; D = R/"docs/rebuild/registers"
now = dt.datetime.now(dt.timezone.utc)
def load(n):
    p = D/f"{n}.json"; return json.loads(p.read_text()) if p.exists() else []
def t(s): return dt.datetime.fromisoformat(s.replace("Z","+00:00"))
def alarms(blocked, handoffs, questions, now=now, gates=None):
    A = []
    # Dec 12 (a sweep wrote string 'artifact' rows and nothing noticed until they fell due): check every row's shape first.
    for b in blocked:
        miss = [k for k in ("id","what","since","unblock","owner_type") if not b.get(k)]
        if miss or b.get("owner_type") not in ("tiffany","claude"): A.append(f"SCHEMA blocked {b.get('id')}: missing/bad {miss or ['owner_type']}")
    for h in handoffs:
        a_ = h.get("artifact")
        if not isinstance(a_, dict) or not a_.get("kind") or not a_.get("ref"): A.append(f"SCHEMA handoff {h.get('id')}: artifact must be {{kind, ref, branch}}, got {type(a_).__name__}")
    if any(x.startswith("SCHEMA") for x in A): return A
    for b in blocked:
        if b.get("cleared"): continue
        age = (now - t(b["since"])).total_seconds()/3600
        if b["owner_type"] == "claude": A.append(f"BLOCKED (Claude can clear, line 1 next turn, {age:.0f}h old): {b['what']} | unblock: {b['unblock']}")
        elif age > 3 and not b.get("shown"): A.append(f"BLOCKED (only Tiffany can clear, {age:.0f}h old, NOT on hq/now): {b['what']} | unblock: {b['unblock']}")
    # Dec 18: this checkout had no origin/rebuild ref, so every hand-off expected on that branch read "HANDOFF MISSING" (a false alarm
    # for h-partner-gaps-claim, whose 68 rows were all owned). Fetch the refs first; a ref that still does not resolve is UNCHECKED, not MISSING.
    for _b in ("rebuild", "partner-catalogs-sqsp"):
        _dst = "origin/rebuild" if _b == "rebuild" else "origin/live"
        subprocess.run(["git","-C",str(R),"fetch","-q","origin",f"{_b}:refs/remotes/{_dst}"],capture_output=True)
    def _ref_ok(b): return subprocess.run(["git","-C",str(R),"rev-parse","--verify","-q",b],capture_output=True).returncode == 0
    for h in handoffs:
        if h.get("received"): continue
        if h["artifact"].get("branch") and h["artifact"]["kind"].startswith("git") and not _ref_ok(h["artifact"]["branch"]):
            A.append(f"HANDOFF UNCHECKED: {h['task'][:80]}: branch {h['artifact']['branch']} does not resolve here (fetch failed)."); continue
        if now < t(h["due"]): continue
        a = h["artifact"]
        if a["kind"] == "git_file":
            r = subprocess.run(["git","-C",str(R),"cat-file","-e",f"{a['branch']}:{a['ref']}"],capture_output=True)
            if r.returncode == 0 and h.get("opened"):
                # a file that already existed proves nothing: it must have CHANGED since the hand-off opened
                lc = subprocess.run(["git","-C",str(R),"log","-1","--format=%cI",a["branch"],"--",a["ref"]],capture_output=True,text=True).stdout.strip()
                if lc and t(lc) >= t(h["opened"]): continue
                A.append(f"HANDOFF MISSING: {h['task']} ({h['from']} -> {h['to']}), {a['ref']} on {a['branch']} not changed since {h['opened']} (last change {lc or 'none'}); due {h['due']}.")
                continue
            if r.returncode == 0: continue
            A.append(f"HANDOFF MISSING: {h['task']} ({h['from']} -> {h['to']}), expected {a['ref']} on {a['branch']} by {h['due']}. Becomes a BLOCKED row for the sender.")
        elif a["kind"] == "git_text":
            r = subprocess.run(["git","-C",str(R),"show",f"{a['branch']}:{a['ref']}"],capture_output=True,text=True)
            if a["contains"] in r.stdout: continue
            A.append(f"HANDOFF MISSING: {h['task']} ({h['from']} -> {h['to']}), expected the text '{a['contains']}' in {a['ref']} on {a['branch']} by {h['due']}.")
        else: A.append(f"HANDOFF UNCHECKED: {h['task']} ({h['from']} -> {h['to']}), due {h['due']}, artifact kind {a['kind']} has no reader yet.")
    qs = {q["id"]: q for q in questions}
    for g, qid in (gates or {}).items():
        q = qs.get(qid)
        if not q or not q.get("asked_at") or not q.get("where_shown"): A.append(f"QUESTION NOT ASKED: gate '{g}' waits on {qid} but it is not in the queue with a time and a place")
    for q in questions:
        if not q.get("answered") and q.get("asked_at") and (now - t(q["asked_at"])).total_seconds() > 86400: A.append(f"QUESTION UNANSWERED >24h: {q['text']} (shown in {q['where_shown']})")
    return A
def never_indexed(branch="origin/live"):
    """Main Dec 14 6:05pm (Tiffany 5:44pm: "a page that hasn't been indexed? That should be an alarm somewhere."):
    every live *-discount-code page needs an indexing request or a waiting-list line within 2 days. Owner: indexing sitting (Claude-clearable)."""
    import tempfile, os
    files = ["scripts/checks/never_indexed_check.py", "docs/google/INDEXING-LEDGER.md", "docs/google/INDEXING-RUN.md"]
    with tempfile.TemporaryDirectory() as td:
        for f in files:
            r = subprocess.run(["git","-C",str(R),"show",f"{branch}:{f}"],capture_output=True)
            if r.returncode: return [f"ALARM never-indexed check could not run: {f} missing on {branch}"]
            os.makedirs(os.path.join(td, os.path.dirname(f)), exist_ok=True); open(os.path.join(td, f),"wb").write(r.stdout)
        for _try in range(3):   # Dec 26: the sitemap read hit 429 (Squarespace rate limit) and the sweep reported a crash; wait and retry
            r = subprocess.run(["python3", os.path.join(td, files[0])],capture_output=True,text=True,timeout=90)
            if "429" not in (r.stderr or "") + r.stdout[-300:]: break
            import time; time.sleep(30 * (_try + 1))
        if "429" in (r.stderr or "") + r.stdout[-300:]: return ["never-indexed check not run: the site rate-limited it (429) three times; next sweep retries (not an alarm)"]
    out = [x.strip() for x in r.stdout.splitlines() if x.startswith("NEVER SENT TO GOOGLE")]
    if r.returncode and not out and "alarm" not in r.stdout: return [f"ALARM never-indexed check failed to run: {(r.stderr or r.stdout).strip()[-200:]}"]
    return [f"ALARM (owner: indexing sitting, Claude-clearable): {x}" for x in out]

def selftest():
    n = dt.datetime(2026,12,8,12,0,tzinfo=dt.timezone.utc)
    bad_b = [{"id":"b1","what":"x","since":"2026-12-08T00:00:00Z","unblock":"y","who_can":"T","owner_type":"tiffany"}]
    bad_h = [{"id":"h1","from":"Main","to":"Sonnet chat","task":"BW redesign","artifact":{"kind":"git_file","ref":"nope/none.md","branch":"HEAD"},"due":"2026-12-08T01:00:00Z"}]
    out = alarms(bad_b, bad_h, [], n, {"sale gate":"q-missing"})
    ok = len(out) == 3 and any(x.startswith("BLOCKED") for x in out) and any(x.startswith("HANDOFF") for x in out) and any(x.startswith("QUESTION NOT ASKED") for x in out)
    print("\n".join(out)); print("selftest:", "PASS (all three known-bad inputs alarm)" if ok else "FAIL"); return 0 if ok else 1
if __name__ == "__main__":
    if "selftest" in sys.argv: sys.exit(selftest())
    gates = json.loads((D/"gates.json").read_text()) if (D/"gates.json").exists() else {}
    A = alarms(load("blocked"), load("handoffs"), load("questions"), gates=gates)
    A += never_indexed()
    print("\n".join(A) if A else "registers clean"); sys.exit(1 if A else 0)
