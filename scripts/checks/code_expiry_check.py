#!/usr/bin/env python3
"""Temporary discount rates AND sale-time page changes must end on time (Dec 3 2026: Royal Mahjong Society kept its Black Friday 20% on our pages
two days after Royal's sale ended Dec 1; the revert was only a DESK line owned by a task that was switched off).
config/code-truth.json 'temporary': {brand: {temp_pct, back_to, until (YYYY-MM-DD, last day), page}}.
FAILS when today (ET) is past 'until' and pct[brand] still equals temp_pct, or the live page still shows 'temp_pct% off'.
Also warns 2 days before an end date so the revert is planned. Run by front_door + the daily read."""
import json, sys, datetime, urllib.request, re
ROOT = __file__.rsplit('/scripts/', 1)[0]
d = json.load(open(f'{ROOT}/config/code-truth.json'))
today = (datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) - datetime.timedelta(hours=5)).date()
bad, warn = [], []
for b, t in d.get('temporary', {}).items():
    if b.startswith('_'): continue
    until = datetime.date.fromisoformat(t['until'])
    if today > until:
        if d['pct'].get(b) == t['temp_pct']: bad.append(f"{b}: code-truth still {t['temp_pct']}% after {until}; back to {t['back_to']}%")
        if t.get('page'):
            try:
                h = urllib.request.urlopen(urllib.request.Request('https://www.mahjmatchmaker.com' + t['page'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf8', 'ignore')
                if re.search(rf"\b{t['temp_pct']}% off", h): bad.append(f"{b}: {t['page']} still shows {t['temp_pct']}% off (ended {until})")
            except Exception as e: warn.append(f"{b}: page fetch failed {e}")
    elif (until - today).days <= 2: warn.append(f"{b}: {t['temp_pct']}% ends {until}; revert to {t['back_to']}% the next morning")


# Part 0 (Dec 3 2026, after Royal's 20% was written only in a free-text note): ANY rate that differs from the standard
# baseline must be a 'temporary' row with an end date, and any note that mentions an end/revert date must have one too.
try:
    base = json.load(open(f'{ROOT}/config/code-pct-baseline.json'))['pct']
    tmp = {k for k in d.get('temporary', {}) if not k.startswith('_')}
    for b, v in d['pct'].items():
        if b in base and base[b] != v and b not in tmp:
            bad.append(f"{b}: rate {v}% differs from standard {base[b]}% but has no 'temporary' row (until/back_to). Add the row, or if permanent update config/code-pct-baseline.json with the brand email as source.")
        if b not in base:
            warn.append(f"{b}: new brand, not in config/code-pct-baseline.json yet: add it")
    DATEWORD = re.compile(r'\b(until|through|ends?|back to|revert)\b.{0,40}\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d', re.I)
    for b, n in d.get('notes', {}).items():
        if isinstance(n, str) and DATEWORD.search(n) and b not in tmp and d['pct'].get(b) != base.get(b, d['pct'].get(b)):
            bad.append(f"{b}: note mentions an end date but there is no 'temporary' row: {n[:90]}")
except FileNotFoundError:
    bad.append("config/code-pct-baseline.json missing")

# Part 2: config/code-paused-reverts.json (every page change made for a sale or a paused code, with its revert date).
PAT = re.compile(r'code paused|is paused|paused during|Black Friday|Cyber Monday|through December 1|BLACKFRIDAY', re.I)
try: rv = json.load(open(f'{ROOT}/config/code-paused-reverts.json'))['rows']
except Exception: rv = []
for r in rv:
    try: due = datetime.date.fromisoformat(str(r.get('revert_on', ''))[:10])
    except ValueError: continue
    pg = r.get('page', '')
    if today < due:
        if (due - today).days <= 2: warn.append(f"{r['brand']}: revert due {due} ({pg})")
        continue
    if not pg.startswith('/'): bad.append(f"{r['brand']}: revert was due {due} ({pg}); check it and delete the row"); continue
    try:
        h = urllib.request.urlopen(urllib.request.Request('https://www.mahjmatchmaker.com' + pg, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf8', 'ignore')
        h = re.sub(r'<script(?![^>]*ld\+json).*?</script>|<style.*?</style>', '', h, flags=re.S)
        m = PAT.search(re.sub(r'<[^>]+>', ' ', h))
        bad.append(f"{r['brand']}: {pg} still shows '{m.group(0)}' (revert was due {due})" if m else f"{r['brand']}: {pg} is reverted: delete its row in config/code-paused-reverts.json")
    except Exception as e: warn.append(f"{r['brand']}: fetch failed {e}")
for w in warn: print('WARN', w)
for x in bad: print('FAIL', x)
print('FAIL' if bad else 'PASS', f'temporary rates: {len(bad)} overdue')
sys.exit(1 if bad else 0)
