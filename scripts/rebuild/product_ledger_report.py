#!/usr/bin/env python3
"""Product ledger report (rebuild step 4): the owner's daily number.
Reads config/new-products-ledger.json from the live branch (git show) and prints/writes ONE number:
rows first seen more than 24h ago that are not done and not held for an ALLOWED reason.
Allowed hold reasons (the Bible's short list): code not confirmed, big-catalog cap, photo fails the bar, not a partner.
Any other hold reason counts against the number (it is a miss). 'never: Splash tile sets' is a standing rule and is reported separately.
Run: python3 scripts/rebuild/product_ledger_report.py -> docs/rebuild/product-ledger-report.md ; prints 'NUMBER: N'
"""
import json, subprocess, datetime, collections, re
BR = 'origin/partner-catalogs-sqsp'
d = json.loads(subprocess.run(['git', 'show', f'{BR}:config/new-products-ledger.json'], capture_output=True, text=True).stdout)['rows']
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5))).replace(tzinfo=None)
ALLOWED = [r'code not confirmed', r'big-catalog', r'photo (fails|hidden)|questionable', r'not a partner']
STANDING = [r'never: splash']
def age_h(r):
    try: return (now - datetime.datetime.strptime(r['first_seen'][:16], '%Y-%m-%dT%H:%M')).total_seconds() / 3600
    except Exception: return None
def stages(r):
    s = []
    if r.get('brand_watch') is False: s.append('brand_watch')
    if r.get('fym') is False and not r.get('fym_hidden'): s.append('fym')
    if r.get('kind') == 'mat' and r.get('gallery') is False: s.append('gallery')
    return s
def classify(r):
    h = (r.get('hold') or '').lower()
    if r.get('done'): return 'done'
    if any(re.search(p, h) for p in STANDING): return 'standing-rule hold'
    if h and any(re.search(p, h) for p in ALLOWED): return 'allowed hold'
    if h: return 'MISS: hold reason not on the list'
    a = age_h(r)
    if not stages(r): return 'no open stage'
    return 'OPEN older than 24h' if a is not None and a > 24 else 'open, under 24h'
c = collections.Counter(); rows_by = collections.defaultdict(list)
for k, r in d.items():
    cl = classify(r); c[cl] += 1; rows_by[cl].append((k, r))
number = c['OPEN older than 24h'] + c['MISS: hold reason not on the list']
by_brand = collections.Counter(r['brand'] for k, r in rows_by['OPEN older than 24h'] + rows_by['MISS: hold reason not on the list'])
open_stage = collections.Counter(s for k, r in rows_by['OPEN older than 24h'] for s in stages(r))
now_s = now.strftime('%Y-%m-%d %H:%M ET')
md = [f'# Product ledger daily number (rebuild step 4)\n\nGenerated {now_s} from config/new-products-ledger.json on the live branch ({len(d)} rows).\n',
      f'## NUMBER: {number}  (rows older than 24h that are not finished and not held for an allowed reason)\n',
      '| Status | Rows |', '|---|---|'] + [f'| {k} | {v} |' for k, v in c.most_common()]
md += ['', '## Open older than 24h, by missing stage', ''] + [f'- {k}: {v}' for k, v in open_stage.most_common()]
md += ['', '## By brand (the number)', ''] + [f'- {b}: {n}' for b, n in by_brand.most_common()]
md += ['', '## Oldest 15 counted rows', '', '| Brand | Product | Kind | First seen | Missing |', '|---|---|---|---|---|']
cnt = sorted(rows_by['OPEN older than 24h'] + rows_by['MISS: hold reason not on the list'], key=lambda x: x[1]['first_seen'])[:15]
for k, r in cnt: md.append(f"| {r['brand']} | {r['title'][:50]} | {r.get('kind')} | {r['first_seen'][:10]} | {', '.join(stages(r)) or r.get('hold','')[:40]} |")
md += ['', '## Owner', '', 'PROPOSED, not yet assigned (a task-prompt edit needs Tiffany\'s approval): the daily "Partner coverage owner" task owns "finish every row older than 24 hours" and reports this number. Until then no one owns it.']
open('docs/rebuild/product-ledger-report.md', 'w').write('\n'.join(md) + '\n')
print('NUMBER:', number); print(dict(c))
