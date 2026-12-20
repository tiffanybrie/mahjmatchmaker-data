#!/usr/bin/env python3
"""FYM auto release gate rule: the new build may not add ONE gate failure the live build does not already have (same gate, same machine).
Live 1.25.22 itself fails builder/fym_gate.py with ~356 lines (old debt + checks this machine cannot run, e.g. WebKit), so 'gate PASS'
means 'no new failure': every failure line of the new build must already be in the live build's output, and where a line carries a
count (e.g. '[162] 498 visible shop links are dead') the count may not grow beyond the tolerance in rules.json gate_tolerance.
A failure line the release REMOVES is reported as fixed.
Usage: gate_delta.py <live gate output> <new gate output>   -> prints NEW / FIXED / GREW lines; exit 1 on any NEW or GREW."""
import re, sys, json, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO, jload

TOL = jload(REPO + 'scripts/fym/auto/rules.json').get('gate_tolerance', {})


def fails(p):
    L = open(p, encoding='utf-8', errors='replace').read().split('\n')
    k = next((n for n, l in enumerate(L) if l.startswith('FYM GATE: FAIL')), None)
    if k is None: return {} if any(l.startswith('FYM GATE: PASS') for l in L) else None
    out = {}
    for l in L[k + 1:]:
        m = re.match(r'\s*\[(\w+[a-z]?)\]', l)
        if not m: continue
        norm = re.sub(r'\d+(\.\d+)?', '#', re.sub(r'(V\d+PIN/|@[0-9a-f]{40}|fym-v\d+-\d+|data:image/[^ ]{0,60})', '', l.strip()))[:400]
        # Dec 20: '(110 inliers vs own 0)' is a SIFT/RANSAC match score that moves a few points run to run on byte-identical photos
        # (1.25.33: 108 -> 110 with the same c/ photos as live). The failure itself (which asset shows which set's photo) still counts.
        nums = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', re.sub(r'\(\d+ inliers vs own \d+\)', '', l)[:200])]
        out.setdefault(norm, (m.group(1), l.strip(), nums))
    return out


a, b = fails(sys.argv[1]), fails(sys.argv[2])
if b is None: print('GATE DELTA: the new gate run did not finish (no FAIL/PASS line)'); sys.exit(1)
if a is None: print('GATE DELTA: the live gate run did not finish'); sys.exit(1)
new, grew, fixed = [], [], []
def items(line):  # '[100] 7 things ...: x; y; z' -> prefix, {x, y, z}
    head, sep, rest = line.partition(': ')
    return (re.sub(r'\d+', '#', head), {re.sub(r'\s+', ' ', x.strip()) for x in rest.split('; ') if x.strip()}) if sep else (None, set())


LIVE_ITEMS = collections.defaultdict(list)
for _, (cid, line, _) in a.items():
    p_, s_ = items(line)
    if p_ and len(s_) > 1: LIVE_ITEMS[p_].append(s_)
for k, (cid, line, nums) in b.items():
    if TOL.get(cid, 0) == 'ignore' and k not in a: continue   # re-checked live every run (text varies run to run): never 'new'
    if k not in a:
        p_, s_ = items(line)
        if p_ and len(s_) > 1 and any(s_ <= old_ for old_ in LIVE_ITEMS[p_]): continue   # same list, fewer items: shrank, not new
        new.append(line); continue
    tol = TOL.get(cid, 0)
    if tol == 'ignore': continue
    old = a[k][2]
    if nums and old and len(nums) == len(old) and any(x - y > float(tol) for x, y in zip(nums, old)): grew.append(f'{line}   (live: {a[k][1][:160]})')
for k, (cid, line, nums) in a.items():
    if k not in b: fixed.append(line)
for x in new: print('NEW  ', x[:400])
for x in grew: print('GREW ', x[:400])
print(f'GATE DELTA: {len(new)} new, {len(grew)} grew, {len(fixed)} fixed (live had {len(a)} failure lines, new build {len(b)})')
for x in fixed[:15]: print('FIXED', x[:200])
sys.exit(1 if new or grew else 0)
