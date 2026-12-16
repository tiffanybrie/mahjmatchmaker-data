#!/usr/bin/env python3
"""Merge the photo-check reviewers' files $FYM_AUTO_WORK/decisions/*.json into decisions.json; list candidates still without a decision."""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WORK, jload, jsave
D = {}
for f in sorted(glob.glob(WORK + '/decisions/*.json')): D.update(jload(f))
C = [c for c in jload(WORK + '/candidates.json')['candidates'] if not c['held']]
miss = [f"#{c['no']} {c['id']}" for c in C if c['id'] not in D]
jsave(WORK + '/decisions.json', D)
print(f"decisions: {len(D)} ({sum(1 for v in D.values() if v.get('ok'))} pass, {sum(1 for v in D.values() if not v.get('ok'))} pulled); missing {len(miss)}: {' '.join(miss[:20])}")
sys.exit(1 if miss else 0)
