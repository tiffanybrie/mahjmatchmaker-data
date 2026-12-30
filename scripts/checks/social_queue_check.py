#!/usr/bin/env python3
"""SOCIAL QUEUE CHECK (front door). Reads registers/social-queue.json and prints every piece that is on HQ Social, or
headed there, without a PASS from the pre-flight. Tiffany Dec 30 2026 1:54pm: "I opened something and it's like, nope,
that's wrong, can't post it ... You're not checking." A piece she can see must already have passed; a FAIL row that is
on HQ is an alarm until the piece is rebuilt and re-checked, or taken off HQ. Exit 1 when any row is not PASS."""
import json, os, sys
R = os.path.join(os.path.dirname(__file__), '..', '..', 'registers', 'social-queue.json')
rows = json.load(open(R))['rows']; bad = [r for r in rows if r.get('result') != 'PASS']
for r in bad: print(f"{r['piece']}: {r.get('result','NOT CHECKED')}" + (' (ON HQ)' if r.get('onHQ') else '') + ': ' + '; '.join(x.split(':')[0] for x in r.get('fails', [])))
sys.exit(1 if bad else 0)
