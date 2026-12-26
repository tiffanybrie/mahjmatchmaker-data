#!/usr/bin/env python3
"""Partner ledger (rebuild step 3). One row per partner brand on the live codes hub, plus pipeline brands.
Read from the live site and the live-branch config via `git show`. Fields it cannot read are 'unknown'.
Run: python3 scripts/rebuild/partner_ledger.py -> docs/rebuild/ledger-partners.{json,md}
"""
import os, json, re, sys, datetime as _dt, subprocess, urllib.request, random, datetime, csv, io
BR = 'origin/partner-catalogs-sqsp'; SITE = 'https://www.mahjmatchmaker.com'
def show(p):
    r = subprocess.run(['git', 'show', f'{BR}:{p}'], capture_output=True, text=True); return r.stdout if r.returncode == 0 else ''
def get(path, _try=0):
    try:
        with urllib.request.urlopen(urllib.request.Request(f'{SITE}{path}?cb={random.randint(1,10**9)}', headers={'User-Agent': 'ledger-check'}), timeout=25) as r:
            return r.status, r.read().decode('utf-8', 'ignore')
    except urllib.error.HTTPError as e:
        if e.code == 429 and _try < 3:   # Dec 22: Squarespace rate-limits the burst of page reads (a sweep read 0 live of 48); wait, retry
            import time; time.sleep(10 * (_try + 1)); return get(path, _try + 1)
        return e.code, ''
    except Exception: return 0, ''
st, hub = get('/mahjong-discount-codes')
if st != 200: sys.exit(f'PARTNER LEDGER NOT RUN: the codes page answered {st} (rate-limited or down); the previous ledger stands, nothing rewritten')
slugs = sorted(set(re.findall(r'href="/([a-z0-9\-]+-discount-code(?:-\d+)?)"', hub)))
routes = json.loads(show('config/link-routes.json') or '{}')
rt = {}
for k, v in (routes.get('brands') or routes.get('routes') or {}).items(): rt[k.lower()] = v
pipe = json.loads(show('config/partners-pipeline.json') or '{}').get('brands', [])
pay = {}
for row in csv.DictReader(io.StringIO(show('docs/payouts/payments.csv'))):
    b = row['brand'].lower()
    if b not in pay or row['date'] > pay[b]: pay[b] = row['date']
def norm(s):
    m = re.match(r'([A-Za-z]{3})[a-z]*\.? (\d{1,2}), (20\d\d)', s)
    return _dt.datetime.strptime(f'{m.group(1)} {m.group(2)} {m.group(3)}', '%b %d %Y').date().isoformat() if m else s
MONTH = r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{1,2}, 20\d\d'
def _late_one(s, code, html):
    name = s.replace('-discount-code', '').replace('-', ' ').title()
    vis = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', '', html, flags=re.S)))
    vs = re.findall(r'verified,? (' + MONTH + ')', vis)
    verified = vs[0] if vs else None
    faq_verified = vs[1] if len(vs) > 1 else None
    dates = sorted(set(re.findall(MONTH, re.sub(r'<[^>]+>', ' ', html))))
    iso = sorted(set(re.findall(r'dateModified"\s*:\s*"(20\d\d-\d\d-\d\d)', html)))
    rows.append({'brand': name, 'page': '/' + s, 'page_live_200': code == 200,
                 'code_named_on_page': ('MAHJMATCH' in html) if code == 200 else 'unknown',
                 'verified_line': verified, 'faq_verified': faq_verified, 'verified_spots_agree': (len({norm(x) for x in vs}) == 1) if vs else None, 'dates_seen_in_text': dates[:6], 'dateModified': iso,
                 'verified_present': bool(verified),
                 'last_payout_row': pay.get(name.lower(), 'none on record'),
                 'route': 'see link-routes.json (not joined yet)'})
rows = []
# Dec 26: Averill read as "NO" (not live) after three 429s while the page was fine. Pages still rate-limited go to the end of
# the run for one more try after a pause; if still unread, the previous ledger row is kept, marked as carried.
_prev = {}
try: _prev = {r['page']: r for r in (lambda d: d if isinstance(d, list) else d.get('rows', []))(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../docs/rebuild/ledger-partners.json'))))}
except Exception: pass
_late = []
for s in slugs + ['\x00LATE']:
    if s == '\x00LATE':
        if not _late: break
        import time as _t; _t.sleep(45); slugs_late = _late; _late = None
        for s2 in slugs_late:
            code, html = get('/' + s2)
            if code != 200 and ('/' + s2) in _prev:
                r0 = dict(_prev['/' + s2]); r0['carried'] = f'page answered {code} twice (rate limit); previous reading kept'; rows.append(r0); continue
            _late_one(s2, code, html)
        break
    code, html = get('/' + s)
    if code in (0, 429) and _late is not None: _late.append(s); continue
    _late_one(s, code, html)
for b in pipe:
    if b.get('brand', '').lower() not in [r['brand'].lower() for r in rows]:
        rows.append({'brand': b['brand'], 'page': None, 'page_live_200': False, 'stage': b.get('stage', '')[:140], 'in_pipeline_not_on_hub': True})
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%MZ')
json.dump({'generated': now, 'hub_status': st, 'rows': rows}, open('docs/rebuild/ledger-partners.json', 'w'), indent=1)
md = [f'# Partner ledger (rebuild step 3)\n\nGenerated {now} from the live hub ({len(slugs)} code pages) plus pipeline brands. `?` = not read.\n',
      '| Brand | Page | Live | Code on page | Verified line | FAQ date | Agree | Last payout row |', '|---|---|---|---|---|---|---|---|']
for r in rows:
    md.append(f"| {r['brand']} | {r.get('page') or 'NOT ON HUB'} | {'yes' if r.get('page_live_200') else 'NO'} | {r.get('code_named_on_page','?')} | {r.get('verified_line') or ('PIPELINE: '+r.get('stage','') if r.get('in_pipeline_not_on_hub') else 'NONE')} | {r.get('faq_verified') or '-'} | {r.get('verified_spots_agree') if r.get('verified_spots_agree') is not None else '-'} | {r.get('last_payout_row','')} |")
open('docs/rebuild/ledger-partners.md', 'w').write('\n'.join(md) + '\n')
print(len(rows), 'rows;', sum(1 for r in rows if r.get('page_live_200')), 'live;', sum(1 for r in rows if r.get('page') and not r.get('verified_present')), 'without verified line;', sum(1 for r in rows if r.get('in_pipeline_not_on_hub')), 'pipeline')
