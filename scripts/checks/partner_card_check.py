#!/usr/bin/env python3
"""Front door: every brand with a code on the live codes hub is on the partner logo card (Tiffany Dec 31 2026 2:34am: "Bloomjong got a
page, got a code ... but this card didn't change ... You need to know why it broke and how to prevent it breaking again").
Why it broke: the card had a hand-typed logo list and no check; onboarding had no card step. Now:
  1. hub brands (config/brand-watch-codes.json, re-read from the live hub at every Brand Watch build) each have a logo file;
  2. the newest built card (assets/hub/partner-brands-*.json) holds exactly those brands;
  3. the card LIVE on the hub is that newest card (file name carries its date).
FAIL on 1 or 2 = fetch the logo into assets/brand/partner-logos/card/ + config/partner-card-logos.json, run scripts/hubgraphic/card_v2.py,
upload it to the hub's image block. It is an onboarding step: a new partner is not onboarded until this passes."""
import json, glob, os, sys, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
hub = [b['brand'] for b in json.load(open(R + 'config/brand-watch-codes.json'))['brands']]
L = json.load(open(R + 'config/partner-card-logos.json'))['logos']; bad = []
nolo = [b for b in hub if b not in L or not os.path.exists(R + 'assets/brand/partner-logos/card/' + L[b]['file'])]
if nolo: bad.append('no logo file: ' + ', '.join(nolo))
cards = sorted(glob.glob(R + 'assets/hub/partner-brands-*.json'))
if not cards: bad.append('no built card on record')
else:
    on = json.load(open(cards[-1]))['brands']
    if set(hub) - set(on): bad.append('on the codes page, NOT on the card: ' + ', '.join(sorted(set(hub) - set(on))))
    if set(on) - set(hub): bad.append('on the card, NOT on the codes page: ' + ', '.join(sorted(set(on) - set(hub))))
    live = json.load(open(R + 'config/brand-watch-codes.json')).get('image') or ''
    d = re.search(r'(\d{4}-\d{2}-\d{2})', os.path.basename(cards[-1])).group(1)
    want = __import__('datetime').date.fromisoformat(d).strftime('%b+%-d+%Y')
    if want not in live: bad.append('newest card (%s) is NOT the one live on the codes page (%s)' % (d, live.rsplit('/', 1)[-1] or 'not read'))
print('partner_card_check:', 'FAIL: ' + '; '.join(bad) if bad else 'PASS (%d brands on the codes page, all on the live card)' % len(hub))
sys.exit(1 if bad else 0)
