#!/usr/bin/env python3
"""Merge the photo-check reviewers' files $FYM_AUTO_WORK/decisions/*.json into decisions.json; list candidates still without a decision.

Dec 26: the same ~26 held-back products (racks with no plain-background photo, lifestyle-only mats...) were photo-checked again every
day. config/fym-auto-decision-cache.json keeps every decision with the product's photo list; a candidate whose photos are unchanged
gets its saved decision, so only new or re-photographed products need a checker.
  merge_decisions.py --need   before the photo checks: fill from the cache, print the ids that still need a checker (and their sheets)
  merge_decisions.py          after the photo checks: merge, save every decision to the cache, report what is missing"""
import os, sys, json, glob, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WORK, REPO, jload, jsave
CACHE = REPO + 'config/fym-auto-decision-cache.json'
cache = jload(CACHE, {}) or {}
def sig(c): return hashlib.sha1('|'.join(sorted(p['src'].split('?')[0] for p in c.get('photos', []))).encode()).hexdigest()[:16]
C = [c for c in jload(WORK + '/candidates.json')['candidates'] if not c['held']]
os.makedirs(WORK + '/decisions', exist_ok=True)
D = {}
for f in sorted(glob.glob(WORK + '/decisions/*.json')): D.update(jload(f))
fromcache = {}
for c in C:
    e = cache.get(c['id'])
    if c['id'] not in D and e and e.get('sig') == sig(c): fromcache[c['id']] = e['d']
if fromcache: jsave(WORK + '/decisions/00-cache.json', fromcache); D.update(fromcache)
miss = [c for c in C if c['id'] not in D]
if '--need' in sys.argv:
    sheets = {}
    for f in sorted(glob.glob(WORK + '/sheets/*.json')):
        j = jload(f); rows = j if isinstance(j, list) else j.get('rows', j.get('items', []))
        for r in rows: sheets[r['id']] = os.path.basename(f)[:-5]
    print(f"NEED: {len(C)} candidates, {len(fromcache)} decided from the cache (photos unchanged), {len(miss)} need a checker")
    by = {}
    for c in miss: by.setdefault(sheets.get(c['id'], '?'), []).append(c['id'])
    for s, ids in sorted(by.items()): print(f"  sheet {s}: {' '.join(ids)}")
    sys.exit(0)
jsave(WORK + '/decisions.json', D)
for c in C:
    if c['id'] in D: cache[c['id']] = {'sig': sig(c), 'd': D[c['id']], 'name': c.get('name', '')[:80]}
jsave(CACHE, cache)
mm = [f"#{c['no']} {c['id']}" for c in miss]
print(f"decisions: {len(D)} ({sum(1 for v in D.values() if v.get('ok'))} pass, {sum(1 for v in D.values() if not v.get('ok'))} pulled; {len(fromcache)} from the cache); missing {len(mm)}: {' '.join(mm[:20])}")
sys.exit(1 if mm else 0)
