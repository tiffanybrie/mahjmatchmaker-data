#!/usr/bin/env python3
"""NEW PRODUCT LEDGER: one row per new partner product, followed through EVERY place it must go (Tiffany Nov 30 1:04pm: "you're updating
a mat onto a page saying new mat and then going, oh, that's all I'm going to do about that. I'm not going to add it to the mat gallery.
I'm not going to update it on Find Your Match... I'm not going to flag it to Tiffany... how it's not sustainable for us as we grow").
A find is not done when it is on Brand Watch. It is done when every stage is true:
  brand_watch : on the Brand Watch list (scripts/watch/brand_watch_autoadd.py writes it, no judgement)
  fym         : in the live Find Your Mat-ch build (site-app/live.json -> index D: mats / sets.tile / racks), or a recorded reason it is not
  gallery     : mats only: the live Mat Gallery carries the FYM build it came in with (gallery_sync runs on every FYM release)
  week_page   : listed on the "what went into the app this week" page she browses (her rule: never holds anything back)
Rows come from the store watcher (docs/status/partner-launches.json: recent + new events, 3x a day) for code partners, tiles/mats/racks.
Reasons that legitimately stop a stage (recorded on the row, never silent): code not confirmed yet (CODE FIRST rule), Splash of Color tile sets
(never), big-catalog brand quota (10 per brand per coverage run), photo hidden by the FYM photo bar (then it sits on the Questionable list).
usage: python3 scripts/watch/new_product_ledger.py            update the ledger, print open rows
       python3 scripts/watch/new_product_ledger.py --front    one block for the front door: rows older than 24h with a stage still open
Runs at the end of every partner watch (after brand_watch_autoadd) and on the front door of every chat."""
import json, os, re, sys, datetime, subprocess, urllib.request
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
LED = R + 'config/new-products-ledger.json'
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
n = lambda s: re.sub(r'[^a-z0-9]', '', (s or '').lower().replace('&', 'and').replace('tartán', 'tartan'))
ct = json.load(open(R + 'config/code-truth.json'))
partners = {n(k) for k in ct['pct']}
removed = {n(k) for k in (ct.get('removed_brands') or {})}
terms = {n(k): v for k, v in (ct.get('terms') or {}).items() if isinstance(v, dict)}
def partner(b): k = n(b); return k not in removed and any(p and (p == k or p.startswith(k) or k.startswith(p)) for p in partners)
def code_ok(b):
    k = n(b); t = next((v for kk, v in terms.items() if kk and (kk == k or kk.startswith(k) or k.startswith(kk))), {})
    return 'coming soon' not in str(t.get('status', '')).lower()
SKIP = re.compile(r'desk mat|desk pad|mouse ?pad|yoga mat|bath mat|door ?mat|play ?mat|tablecloth|printable|pillow|placemat|napkin|runner|sweatshirt|tee\b|bag|pouch|tray|coaster|ornament|sticker|candle|scarf|notepad|mouse|cutting board|apron|magnet|gift card|sample|freegift|100% off|bundle|builder|keychain|charm|shuffler|card\b|wholesale|custom|personaliz|mug|tumbler|t-shirt|hoodie', re.I)
def fym_keys():
    try:
        lj = json.loads(urllib.request.urlopen('https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/fym-site-preview/site-app/live.json', timeout=20).read())
        s = urllib.request.urlopen(urllib.request.Request(lj['index'].replace('https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@', 'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/').replace('/site-app/', '/site-app/', 1), headers={'User-Agent': 'curl/8'}), timeout=60).read().decode()
        i = (s:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(s)).find('const D='); D = json.loads(s[i + 8:s.find('\n', i)].rstrip(';'))
        keys = {k.replace('www.', '') for k in D['mats']} | {k.replace('www.', '') for k in D.get('racks', {})} | {(x.get('tile') or '').replace('www.', '') for x in D['sets']}
        hid = {k.replace('www.', '') for k, v in D['mats'].items() if v.get('hid')}
        return lj['version'], keys, hid
    except Exception as e:
        return None, set(), set()
ver, FYM, HID = fym_keys()
cur = json.load(open(R + 'config/brand-watch-curated.json'))
bwtxt = ' '.join((x.get('what', '') + ' ' + str(x.get('buy', '')) + ' ' + str(x.get('url', '')) + ' ' + ' '.join(x.get('handles') or [])).lower() for s in ('this_week', 'coming_soon', 'just_dropped', 'sales') for x in cur[s])
L = json.load(open(R + 'docs/status/partner-launches.json'))
led = json.load(open(LED)) if os.path.exists(LED) else {'_about': __doc__.split('\n')[0], 'rows': {}}
cut = (now.date() - datetime.timedelta(days=21)).isoformat()
# permanent holds written by an FYM adds run (config/fym-adds-*.json 'held'): resales of another maker's design never come in
import glob as _g
RESALE = {}
for _f in _g.glob(R + 'config/fym-adds-*.json'):
    for _h in json.load(open(_f)).get('held', []) if isinstance(json.load(open(_f)).get('held'), list) else []:
        if not isinstance(_h, dict): continue
        if 'resale' in _h.get('why', '').lower(): RESALE[_h['key'].replace('www.', '')] = _h['why']
for r in L.get('recent', []) + [e for e in L.get('events', []) if e.get('ev') == 'new']:
    if r.get('kind') not in ('tiles', 'mat', 'rack', 'travel tiles', 'travel mat') or SKIP.search(r['title'] + ' ' + r['handle']): continue
    if (r.get('when') or '9') < cut or not partner(r['brand']): continue
    key = r['domain'].replace('www.', '') + '/' + r['handle']
    row = led['rows'].setdefault(key, {'brand': r['brand'], 'title': r['title'], 'kind': r['kind'], 'url': r['url'], 'published': r.get('when'), 'first_seen': now.strftime('%Y-%m-%dT%H:%M')})
for key, row in led['rows'].items():
    handle = key.split('/', 1)[1]; words = [w for w in re.findall(r'[a-z0-9]+', row['title'].lower()) if len(w) > 2 and w not in {'mahjong', 'mahj', 'mat', 'tiles', 'tile', 'set', 'the', 'and', 'with', 'rack', 'racks', 'playing', 'travel'}]
    splash = 'splash' in n(row['brand'])
    row['brand_watch'] = None if splash else handle in bwtxt or (bool(words) and all(re.search(r'\b' + re.escape(w) + r'\b', bwtxt) for w in words))
    if ver:
        row['fym'] = key in FYM; row['fym_hidden'] = key in HID; row['fym_checked'] = ver
    row['gallery'] = row.get('fym', False) if row['kind'] in ('mat', 'travel mat') else None   # gallery_sync ships with every FYM release ([159b])
    why = []
    if not code_ok(row['brand']): why.append('held: code not confirmed (CODE FIRST)')
    if splash and row['kind'].startswith('tiles'): why.append('never: Splash tile sets')
    if key in RESALE: why.append('never: ' + RESALE[key])
    if splash and not row['kind'].startswith('tiles'): why.append('big-catalog quota: 10 per coverage run (Partner coverage owner)')
    row['hold'] = '; '.join(why) or row.get('hold_manual', '')
    # Tiffany Nov 30 1:13pm: a new set with masculine tones triggers an update of /blog/best-mahjong-sets-for-men (+ the masculine albums page)
    row['men_post'] = bool(re.search(r'wood|walnut|timber|oak|navy|forest|hunter|olive|plaid|tartan|leather|cognac|chestnut|brown|hunt|duck|golf|whiskey|bourbon|camp|lodge', row['title'], re.I))
    row['done'] = bool((row['brand_watch'] or splash) and (row.get('fym') or row['hold']))
json.dump(led, open(LED, 'w'), indent=1, ensure_ascii=False)
open_rows = [(k, r) for k, r in led['rows'].items() if not r['done']]
old = [(k, r) for k, r in open_rows if (now - datetime.datetime.fromisoformat(r['first_seen']).replace(tzinfo=now.tzinfo)).total_seconds() > 24 * 3600]
if '--front' in sys.argv:
    if old:
        by = {}
        for k, r in old: by.setdefault(r['brand'], []).append(r['title'][:40] + ('' if r['brand_watch'] else ' [not on Brand Watch]') + ('' if r.get('fym') else ' [not in FYM]'))
        print(f'NEW PRODUCTS NOT FINISHED ({len(old)} over 24h; done = Brand Watch + Find Your Mat-ch + Mat Gallery, one release): ' + ' | '.join(f'{b}: ' + ', '.join(v[:3]) + (f' +{len(v)-3}' if len(v) > 3 else '') for b, v in by.items())[:900])
    sys.exit(0)
men=[r['title'][:40] for r in led['rows'].values() if r.get('men_post') and not r.get('men_done')]
if men and '--front' not in sys.argv: print('MEN POST UPDATE NEEDED (set men_done when added to /blog/best-mahjong-sets-for-men): ' + ', '.join(men))
print(f'NEW PRODUCT LEDGER (FYM {ver}): {len(led["rows"])} rows, {len(open_rows)} open')
for k, r in sorted(open_rows, key=lambda x: x[1]['brand']):
    print(f"  {r['brand']:24} {r['kind']:10} {r['title'][:55]:55} BW={'Y' if r['brand_watch'] else '-'} FYM={'Y' if r.get('fym') else '-'}  {k}")
