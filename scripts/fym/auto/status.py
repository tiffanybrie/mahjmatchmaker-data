#!/usr/bin/env python3
"""Write docs/status/fym-auto.json for this run (RUNBOOK step 6), shipped, nothing new or blocked.
Usage: status.py shipped | status.py nothing | status.py blocked "<step>: <exact reason>"
Prints SAY-IT when the blocked reason differs from the one on file (the run then posts it ONCE to HQ hq/now fyi), else QUIET."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

P = REPO + 'docs/status/fym-auto.json'
old = jload(P, {}) or {}
st = state(); SUM = jload(WORK + '/summary.json', {}) or {}
mode = sys.argv[1]
o = {'_about': 'FYM auto release (scripts/fym/auto/RUNBOOK.md): one line per run. proof_of_run turns red after 30h without a write.',
     'date': now().isoformat(timespec='seconds'), 'result': mode, 'live_before': st.get('live'),
     'live_after': st.get('shipped') if mode == 'shipped' else st.get('live'),
     'added': SUM.get('counts'), 'stock': SUM.get('stock_counts'), 'held': len(SUM.get('held', [])), 'pulled_by_photo_check': len(SUM.get('rejected', [])),
     'blocked': sys.argv[2] if mode == 'blocked' else None,
     'last_blocked_said': old.get('last_blocked_said'),
     # RUNBOOK "Table view walls batch": the daily run starts the next batch when this is 48 h old
     'walls_last': (now().isoformat(timespec='seconds') + ' ' + SUM.get('label', '')) if (mode == 'shipped' and SUM.get('kind') == 'backs' and 're-cut' not in SUM.get('label', '')) else old.get('walls_last')}
if mode == 'blocked':
    if (old.get('last_blocked_said') or '') != sys.argv[2]: o['last_blocked_said'] = sys.argv[2]; o['hq_told'] = False; print('SAY-IT (then set hq_told true once the HQ item is written)')
    else: o['hq_told'] = old.get('hq_told', False); print('QUIET (same reason already said)')
else:
    o['last_blocked_said'] = None
hist = old.get('history', [])[-29:] + [{k: o[k] for k in ('date', 'result', 'live_after', 'added', 'blocked')}]
o['history'] = hist
jsave(P, o)
print('status written:', mode, o['live_after'])
