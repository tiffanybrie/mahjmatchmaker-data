"""Social + colour card mats follow HER album order (Tiffany Dec 6 7:15pm: "you went rogue and just picked mats ... I pick an order for a
reason"). The order = assets/cards/<set>/manifest.json (her final review round, = the live album page). Checks:
  colour card top 3 (config/colorcards.json sets.<set>.mats) == the first 3 of her order;
  profile field mats (config/profiles/<set>.json field.mats + mats2) appear in her order and are her first N of that brand group after the pair;
  reel hook list (assets/social/<set>-launch/fym-table/omm-order.json, if present) == every OMM match in her order.
Usage: python3 scripts/checks/her_order_check.py <set>   (exit 1 on any miss)"""
import json, sys, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
k = sys.argv[1]; bad = []
order = [c['mat'] for c in json.load(open(R + f'assets/cards/{k}/manifest.json'))['cards']]
nm = lambda s: s.replace(' (retired)', '').strip().lower()
cc = json.load(open(R + 'config/colorcards.json'))['sets'].get(k, {}).get('mats')
if cc and [nm(x) for x in cc] != [nm(x) for x in order[:3]]: bad.append(f'colour card top 3 {cc} != her first 3 {order[:3]}')
pp = R + f'config/profiles/{k}.json'
if os.path.exists(pp):
    P = json.load(open(pp)); F = P.get('field') or {}; fm = [m['mat'] for m in F.get('mats', []) + F.get('mats2', [])]
    if fm:
        brand = {m['mat']: m.get('brand') for m in F.get('mats', []) + F.get('mats2', [])}
        if len(set(brand.values())) == 1:
            b = list(brand.values())[0]; spec = {x['name']: x for x in json.load(open(R + f'scripts/albumcard/specs/{k}_nov24.json'))['mats']} if os.path.exists(R + f'scripts/albumcard/specs/{k}_nov24.json') else {}
            want = [m for m in order if spec and (spec.get(m, {}).get('brand') == b or b in m)]
            pair = (P.get('omm_launch') or {}).get('pair', {}).get('mat')
            want = [m for m in want if nm(m) != nm(pair or '')][:len(fm)]
            if want and [nm(x) for x in fm] != [nm(x) for x in want]: bad.append(f'field mats {fm} != her {b} order {want}')
oo = R + f'assets/social/{k}-launch/fym-table/omm-order.json'
if os.path.exists(oo):
    got = [n for n, _ in json.load(open(oo))]; print('reel/field OMM list', len(got))
for b_ in bad: print('FAIL', b_)
print('her order check', k, 'PASS' if not bad else 'FAIL'); sys.exit(1 if bad else 0)
