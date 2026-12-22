#!/usr/bin/env python3
"""Album ledger (rebuild step 2). One row per album, Beaumont first.
Verifies what can be read from the live site; everything else is 'unknown'
(never assumed done). Reads the live branch config via `git show`.
Run: python3 scripts/rebuild/album_ledger.py   -> docs/rebuild/ledger-albums.{json,md}
"""
import json, re, subprocess, urllib.request, random, datetime, sys, os
BR = 'origin/partner-catalogs-sqsp'
SITE = 'https://www.mahjmatchmaker.com'
def show(p):
    r = subprocess.run(['git', 'show', f'{BR}:{p}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''
def get(path, _try=0):
    u = f'{SITE}{path}?cb={random.randint(1,10**9)}'
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'ledger-check'}), timeout=25) as r:
            return r.status, r.read().decode('utf-8', 'ignore')
    except urllib.error.HTTPError as e:
        if e.code == 429 and _try < 2:   # Dec 21: Squarespace rate-limits the burst of page reads; wait and retry
            import time; time.sleep(8 * (_try + 1)); return get(path, _try + 1)
        return e.code, ''
    except Exception as e:
        return 0, ''
slots = json.loads(show('config/album-launch-slots.json') or '{}').get('slots', {})
bp = json.loads(show('config/album-brand-pages.json') or '{}')
names = subprocess.run(['git', 'ls-tree', '--name-only', f'{BR}', 'config/album-records/'], capture_output=True, text=True).stdout.split()
recs = {}
for n in names:
    try:
        d = json.loads(show(n)); recs[d.get('set') or os.path.basename(n)[:-5]] = d
    except Exception: pass
order = ['beaumont'] + sorted(set(list(recs) + list(slots)) - {'beaumont'})
hub_status, hub = get('/mahjong-tile-matches')
links_status, links_html = get('/links')
import re as _re
_il = open(os.path.join(os.path.dirname(__file__), '..', '..', 'docs/rebuild/ledger-indexing.md')).read() if os.path.exists(os.path.join(os.path.dirname(__file__), '..', '..', 'docs/rebuild/ledger-indexing.md')) else ''
def _indexed(slug): return any(('/'+slug) in l and '| OK |' in l for l in _il.splitlines())
brand_cache = {}
_ov = {}
_op = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs/rebuild/album-overrides.json')
if os.path.exists(_op): _ov = json.load(open(_op))
def _hq_albums(r):
    # Tiffany Dec 10 10:53am: every review page sent or republished is on HQ Albums (hq/albums rows + items, its round).
    # Proof = record hq_albums {at, round, url} written by scripts/albumreview/hq_albums.py mark (album_gate [10g]).
    if r.get('live') or str(r.get('status', '')).startswith('CANCELLED'): return 'n/a (live or cancelled)'
    rv = r.get('review') if isinstance(r.get('review'), dict) else {}
    url = rv.get('url') or r.get('review_url')
    sends = [(v, 1) for v in [rv.get('sent')] if v] + [(v, int(k[5:-5])) for k, v in rv.items() if re.fullmatch(r'round\d+_sent', k) and v]
    if not url or not sends: return 'no review sent' if not url else 'unknown'
    t, rnd = max(sends, key=lambda x: datetime.datetime.fromisoformat(x[0].replace('Z', '+00:00')))
    h = r.get('hq_albums') or {}
    try:
        ok = h.get('url') == url and int(h.get('round') or 0) >= rnd and datetime.datetime.fromisoformat(h['at'].replace('Z', '+00:00')) >= datetime.datetime.fromisoformat(t.replace('Z', '+00:00'))
    except Exception: ok = False
    return ok
# Tiffany Dec 10 11:38am (Goat said "in Find Your Mat-ch" while the live app had no Goat set): fym_wired = the album's
# FYM set is in the LIVE build. Read from the live branch's docs/status/fym-live-keys.json (written by
# scripts/checks/fym_live_check.py), trusted only when its index matches fym-site-preview site-app/live.json.
_afs = (json.loads(show('config/album-fym-sets.json') or '{}').get('colorcards') or {})
_flk = json.loads(show('docs/status/fym-live-keys.json') or '{}')
_lj = subprocess.run(['git', 'show', 'origin/fym-site-preview:site-app/live.json'], capture_output=True, text=True)
try: _lji = json.loads(_lj.stdout)['index'] if _lj.returncode == 0 else None
except Exception: _lji = None
def _fym_wired(s):
    slug = _afs.get(s)
    if not slug: return 'no FYM set mapped'
    if not _flk.get('sets') or (_lji and _flk.get('index') != _lji): return 'unknown'
    return slug in _flk['sets']
rows = []
for s in order:
    r = recs.get(s, {})
    slug = f'{s}-mahjong-tile-matches'
    st, html = get('/' + slug)
    brand = (bp.get(slug) or {}).get('brand')
    if brand and brand not in brand_cache:
        brand_cache[brand] = get('/' + brand)
    bhtml = brand_cache.get(brand, (0, ''))[1] if brand else ''
    row = {
        'album': r.get('name') or s, 'set': s, 'brand': r.get('brand'),
        'slot': slots.get(s), 'record_status': (r.get('status') or '')[:160],
        'steps': {
            'album_page_live_200': True if st == 200 else ('unknown (rate-limited 429)' if st == 429 else False),  # Dec 21: Squarespace 429 read as 'not live'
            'listed_on_hub': (slug in hub) if hub_status == 200 else 'unknown',
            'listed_on_brand_page': (slug in bhtml) if brand and bhtml else ('exempt (no brand page)' if brand is None else 'unknown'),
            'review_on_hq_albums': _hq_albums(r),
            'links_page': (slug in links_html) if links_status == 200 else 'unknown', 'fym_wired': _fym_wired(s), 'album_opens_set_in_fym': (bool(re.search(r'find-your-match[^"\' <]*' + re.escape(s), html, re.I)) if st == 200 else 'unknown'), 'indexing_requested': True if _indexed(slug) else 'unknown',
            # docs/rebuild/ALBUM-STEPS.md (Tiffany Dec 9): social is part of album creation; Pinterest paused.
            'match_cards_final': 'unknown', 'profile_cards_final': 'unknown', 'ordered_by_her': 'unknown',
            'social_drafts_on_review_card': 'unknown', 'social_approved_by_her': 'unknown', 'launch_date_set_by_her': 'unknown',
            # read from the live page (Tiffany Dec 12: Goat launched without it and she had to ask): the carousel block's images carry
            # alt "<Set> dating profile, slide N" (site/livepatch/*/build_block.py CAROUSEL)
            'carousel_on_album_page': (len(re.findall(r'dating profile, slide \d', html)) >= 3) if st == 200 else 'unknown', 'carousel_posted_planoly': 'unknown', 'carousel_story_posted_planoly': 'unknown',
            'middle_card_posted_planoly': 'unknown', 'reel_in_hq_social': 'unknown', 'fb_group_public_post': 'unknown', 'email_sent': 'unknown',
        },
    }
    for k, v in (_ov.get(s) or {}).items():
        if k not in ('source',) and row['steps'].get(k) == 'unknown': row['steps'][k] = v[0]; row.setdefault('notes', {})[k] = v[1]
    rows.append(row)
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%MZ')
out = {'generated': now, 'rule': 'true/false = read from the live site just now. unknown = nothing checked it; never read as done.', 'rows': rows}
json.dump(out, open('docs/rebuild/ledger-albums.json', 'w'), indent=1)
cols = list(rows[0]['steps'])
md = [f'# Album ledger (rebuild step 2)\n\nGenerated {now}. Beaumont is row 1. `yes/no` = read from the live site; `?` = nothing verifies it yet (not done).\n',
      '| Album | Slot | ' + ' | '.join(cols) + ' |', '|' + '---|' * (len(cols) + 2)]
for r in rows:
    f = lambda v: 'yes' if v is True else ('no' if v is False else ('?' if v == 'unknown' else str(v)))
    md.append(f"| {r['album']} | {r['slot'] or ''} | " + ' | '.join(f(r['steps'][c]) for c in cols) + ' |')
open('docs/rebuild/ledger-albums.md', 'w').write('\n'.join(md) + '\n')
print(len(rows), 'rows;', sum(1 for r in rows if r['steps']['album_page_live_200'] is True), 'live pages;', sum(1 for r in rows if str(r['steps']['album_page_live_200']).startswith('unknown')), 'unknown (429)')
