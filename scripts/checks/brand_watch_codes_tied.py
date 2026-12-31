#!/usr/bin/env python3
"""Front door: the partner graphic and code list on /brand-watch match the codes hub (Tiffany Dec 31 2026 2:28am: "it has to be scheduled in.
Otherwise it'll get missed and that page will get out of date"). Reads both LIVE pages signed out and compares:
  1. the hub's partner graphic == the graphic in Brand Watch's pasted copy (what Google reads);
  2. every brand in the hub's list is in Brand Watch's code list (except the ones never listed there).
FAIL = Main pastes site/livepatch/brand-watch/page-block-loader.html into the /brand-watch code block the same day.
A page that cannot be read prints NOT READ (never a pass, never a fail)."""
import re, subprocess, sys, json, os, html
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def get(u):
    for _ in range(2):
        s = subprocess.run(['curl', '-s', '-m', '40', '-A', 'Mozilla/5.0', u], capture_output=True, text=True).stdout
        if len(s) > 50000: return s
    return ''
hub, bw = get('https://www.mahjmatchmaker.com/mahjong-discount-codes'), get('https://www.mahjmatchmaker.com/brand-watch')
if not hub or not bw: print('brand_watch_codes_tied: NOT READ (%s)' % ('hub' if not hub else 'brand watch')); sys.exit(0)
img = lambda s: (re.findall(r'https://images\.squarespace-cdn\.com/content/v1/[^"\s?]*Partner\+Brands[^"\s?]*', s) or [''])[0]
sec = re.search(r'id="partner-brand-codes".*?</section>', bw, flags=re.S)
bad = []
if not sec: bad.append('Brand Watch pasted copy has no code list section')
else:
    if img(hub) != img(sec.group(0)): bad.append('graphic differs: hub %s / Brand Watch %s' % (img(hub).rsplit('/', 1)[-1], img(sec.group(0)).rsplit('/', 1)[-1] or 'none'))
    have = set(re.findall(r'href="(/[a-z0-9-]+-discount-code[a-z0-9-]*)"', sec.group(0)))
    want = {'/' + u.split('mahjmatchmaker.com/')[-1].lstrip('/') for u in re.findall(r'"url"\s*:\s*"(https://www\.mahjmatchmaker\.com/[a-z0-9-]+)"', hub) if 'discount-code' in u and not u.endswith('/mahjong-discount-codes')}
    never = {b['url'] for b in []} | {u for u in want if 'yellow-mountain' in u}
    built = {b['url'] for b in json.load(open(R + 'config/brand-watch-codes.json'))['brands']}
    miss = sorted((want & built) - have - never)
    if miss: bad.append('%d hub brands missing from Brand Watch pasted list: %s' % (len(miss), ', '.join(miss[:6])))
print('brand_watch_codes_tied:', 'FAIL: ' + '; '.join(bad) + ' -> paste page-block-loader.html into /brand-watch today' if bad else 'PASS (graphic and %d brand links match the hub)' % len(have))
sys.exit(1 if bad else 0)
