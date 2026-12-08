#!/usr/bin/env python3
"""Mechanical gates from Main's Dec 7 failure audit (docs/audits/system-failures-2026-12-07.md on partner-catalogs-sqsp).
 plan FILE              a plan must end with a line 'Needs from you: <thing, by when>' or 'Needs from you: nothing'. Fails otherwise.
 layout BLOCK_HTML SEEN_JSON   a Brand Watch block may publish only if (1) its <style> contains the '.fe-block:has(.bw)' page rule and
                        (2) SEEN_JSON records it was seen on the LIVE page at desktop AND phone width: {"desktop": "<iso time>", "phone": "<iso time>"}.
 post NEW PREVIOUS      group post draft: fails if it repeats any line/item (bullets or names) already in the previous post. Prints repeats.
 fresh PUBLISHED LIST   draft gate: fails when PUBLISHED (published.json) is older than LIST (curated list) by mtime.
 selftest               every gate is run on a known-bad input and must fail.
Exit 1 on any failure."""
import sys, json, re, os
def plan(p):
    lines = [l.strip() for l in open(p).read().strip().splitlines() if l.strip()]
    ok = bool(lines) and re.match(r"(?i)^\**needs from you\**:\s*\S+", lines[-1]) is not None
    print("PASS" if ok else "FAIL: plan does not end with a 'Needs from you:' line"); return ok
def layout(blk, seen):
    h = open(blk).read(); ok = True
    if ".fe-block:has(.bw)" not in h: print("FAIL: block <style> lacks the .fe-block:has(.bw) page rule (collapsed to ~215px on Dec 7)"); ok = False
    try: s = json.load(open(seen))
    except Exception: s = {}
    for w in ("desktop", "phone"):
        if not s.get(w): print(f"FAIL: not seen on the LIVE page at {w} width"); ok = False
    if ok: print("PASS")
    return ok
def post(new, prev):
    n = open(new).read(); p = open(prev).read().lower()
    items = [re.sub(r"^[\W_]+", "", l).strip() for l in n.splitlines() if len(l.strip()) > 12]
    rep = [i for i in items if i.lower() in p]
    for r in rep: print("REPEAT:", r[:100])
    print("PASS" if not rep else f"FAIL: {len(rep)} repeated lines"); return not rep
def fresh(pub, lst):
    ok = os.path.getmtime(pub) >= os.path.getmtime(lst)
    print("PASS" if ok else "FAIL: published.json is older than the curated list (draft built from a stale source)"); return ok
def selftest():
    import tempfile, time
    d = tempfile.mkdtemp(); f = lambda n, t: (open(f"{d}/{n}", "w").write(t), f"{d}/{n}")[1]
    r = [not plan(f("p", "Plan: do x\nthen y")), not layout(f("b", "<style>.bw{}</style>"), f("s", "{}")),
         not post(f("n", "Welcome Lemondrop to the program this week"), f("v", "Welcome Lemondrop to the program this week and more")),
         None]
    a = f("pub", "x"); time.sleep(0.05); b = f("lst", "y"); r[3] = not fresh(a, b)
    ok = all(r); print("selftest:", "PASS (all four gates fail on bad input)" if ok else f"FAIL {r}"); return ok
if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    ok = {"plan": lambda: plan(sys.argv[2]), "layout": lambda: layout(sys.argv[2], sys.argv[3]), "post": lambda: post(sys.argv[2], sys.argv[3]),
          "fresh": lambda: fresh(sys.argv[2], sys.argv[3]), "selftest": selftest}.get(c, lambda: (print(__doc__), False)[1])()
    sys.exit(0 if ok else 1)
