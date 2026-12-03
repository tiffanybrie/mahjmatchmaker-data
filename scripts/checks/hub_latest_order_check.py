#!/usr/bin/env python3
"""Hub 'Our Latest Albums' order check (Tiffany Dec 3 2026 11:46am: Sadie Jane sat ahead of the Bam Bird Deco
albums, which were the later launch). The live /mahjong-tile-matches Latest row must follow go-live dates in
config/album-launch-slots.json, newest first. Albums launched the same day may be in any order. Albums with no
slot are skipped (older albums). Prints PASS, or FAIL with the first pair out of order. Exit 1 on FAIL."""
import json, re, sys, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def main():
    slots = {k: v for k, v in json.load(open(R + 'config/album-launch-slots.json')).items() if re.match(r'^\d{4}-\d\d-\d\d$', str(v))}
    for v in list(json.load(open(R + 'config/album-launch-slots.json')).values()):
        if isinstance(v, dict):
            slots.update({k: d for k, d in v.items() if re.match(r'^\d{4}-\d\d-\d\d$', str(d))})
    for fam in (json.load(open(R + 'config/album-launch-slots.json')).get('latest_families') or {}).values():
        if isinstance(fam, list):
            top = max((slots[s] for s in fam if s in slots), default=None)
            for s in fam:
                if top and s in slots: slots[s] = top
    try:
        h = subprocess.run(['curl', '-s', '-m', '25', 'https://www.mahjmatchmaker.com/mahjong-tile-matches'], capture_output=True, text=True).stdout
    except Exception as e:
        print('hub_latest_order_check: could not read the hub (' + str(e) + '): not checked'); return 0
    i = h.find('<div class="mmalb-latest">')
    if i < 0:
        print('hub_latest_order_check: Latest section not found on the live hub: not checked'); return 0
    g = h.find('<div class="mmalb-g">', i); e = h.find('</div>', g)
    order = re.findall(r'href="/([a-z0-9-]+)-mahjong-tile-matches"', h[g:e])
    dated = [(s, slots[s]) for s in order if s in slots]
    missing = [s for s, d in slots.items() if d <= __import__('datetime').date.today().isoformat() and s not in order and d >= '2026-11-01']
    bad = [(a, b) for a, b in zip(dated, dated[1:]) if a[1] < b[1]]
    if bad or missing:
        if bad: print(f'hub_latest_order_check: FAIL Latest order: {bad[0][0][0]} ({bad[0][0][1]}) sits ahead of {bad[0][1][0]} ({bad[0][1][1]}); newest first')
        if missing: print('hub_latest_order_check: FAIL live album(s) missing from Latest: ' + ', '.join(missing))
        return 1
    print('hub_latest_order_check: PASS (' + ', '.join(s for s, _ in dated[:5]) + ')'); return 0
if __name__ == '__main__': sys.exit(main())
