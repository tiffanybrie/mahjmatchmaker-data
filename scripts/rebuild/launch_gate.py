#!/usr/bin/env python3
"""Launch gate (rebuild step 2). Reads docs/rebuild/ledger-albums.json.
FAIL (exit 1) if any album whose slot date has arrived (or whose page is live) has a step marked
False. Steps marked 'unknown' are listed as UNVERIFIED and never count as done.
Usage: python3 scripts/rebuild/launch_gate.py [--strict]   (--strict also fails on unknown)
"""
import json, sys, datetime
strict = '--strict' in sys.argv
d = json.load(open('docs/rebuild/ledger-albums.json'))
today = datetime.date.today().isoformat()
fails, unver = [], []
for r in d['rows']:
    st = r['steps']
    if st.get('album_page_live_200') is True:
        if st.get('carousel_on_album_page') is False:   # read from the live page: a real NO, shown first and by name on the front door
            fails.append(f"{r['album']}: CAROUSEL MISSING, album page is live without her dating-profile carousel")
        for k in ('launch_date_set_by_her', 'social_approved_by_her'):
            if st.get(k) is not True: fails.append(f"{r['album']}: LAUNCHED SILENTLY, page live but {k} not done (ALBUM-STEPS.md)")
    due = st['album_page_live_200'] or (r['slot'] and r['slot'] <= today)
    if not due: continue
    for k, v in r['steps'].items():
        if k == 'carousel_on_album_page': continue
        if v is False: fails.append(f"{r['album']}: {k} = NO")
        elif v == 'unknown': unver.append(f"{r['album']}: {k}")
print(f'GATE {"FAIL" if fails or (strict and unver) else "PASS"}: {len(fails)} failed steps, {len(unver)} unverified')
for f in fails: print('  FAIL', f)
for u in unver[:20]: print('  UNVERIFIED', u)
sys.exit(1 if fails or (strict and unver) else 0)
