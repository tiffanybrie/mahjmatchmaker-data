#!/usr/bin/env python3
"""Brand-by-brand code list for the bottom of /brand-watch (Tiffany Dec 31 2026 2:07am: "relisting the codes by name with each brand
and what the exact discount code is ... an abbreviated version"). Reads the brand list from the LIVE codes hub (/mahjong-discount-codes,
its ItemList) and each brand's code + saving from config/code-truth.json. Writes config/brand-watch-codes.json, which
scripts/site_brand_watch.py prints. scripts/site_brand_watch.py runs it at the start of every build (three times a day), so the list AND the graphic follow the hub with no step to remember.
Never lists: Yellow Mountain Imports (never on Brand Watch), a brand with no code, a typed code for Tigre de Tartan (image only)."""
import json, re, subprocess, sys, os, html, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
src = sys.argv[1] if len(sys.argv) > 1 else None
s = open(src, encoding='utf-8', errors='replace').read() if src else subprocess.run(['curl', '-s', '-m', '40', '-A', 'Mozilla/5.0', 'https://www.mahjmatchmaker.com/mahjong-discount-codes'], capture_output=True, text=True).stdout
items = []
for j in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', s, flags=re.S):
    try: d = json.loads(j)
    except Exception: continue
    def walk(o):
        if isinstance(o, dict):
            if o.get('@type') == 'ItemList':
                for it in o.get('itemListElement', []):
                    x = it.get('item') if isinstance(it.get('item'), dict) else it
                    n = x.get('name') or it.get('name'); u = x.get('url') or x.get('@id') or it.get('url')
                    if n and u: items.append((html.unescape(n), u))
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d)
if len(items) < 30: sys.exit('brand_watch_codes: the hub ItemList was not read (%d brands); nothing written' % len(items))
C = json.load(open(R + 'config/code-truth.json'))
key = lambda t: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower().replace('the ', ''))
out = []; skipped = []
for n, u in items:
    # the hub's own ItemList line is the vetted wording ("Mahjong Register: 10% off with MAHJMATCH (excludes racks)"): keep it word for word
    name, _, phrase = n.partition(': '); name = name.strip(); phrase = phrase.strip(); k = key(name)
    t = next((v for kk, v in C['terms'].items() if key(kk) == k or key(kk).startswith(k) or k.startswith(key(kk))), {}) or {}
    if 'yellowmountain' in k: skipped.append((name, 'never on Brand Watch')); continue
    if not phrase or 'coming soon' in phrase.lower(): skipped.append((name, 'no code yet')); continue
    if t.get('code_visible') == 'image_only': phrase = re.sub(r'\s*with (code )?MAHJMATCH\b', '', phrase, flags=re.I).strip() + ', code on the brand page'   # Tigre: never a typed code beside the name
    url = u if 'mahjmatchmaker.com' not in u and u.startswith('http') else '/' + u.split('mahjmatchmaker.com/')[-1].lstrip('/')
    out.append({'brand': name, 'url': url, 'phrase': phrase})
# THE GRAPHIC IS TIED TO THE HUB (Tiffany Dec 31 2026 2:28am: "Anytime you update the one graphic, you have to update the second graphic. Or maybe tie them together"):
# the partner graphic on Brand Watch is whichever one the live codes hub shows. Change it on the hub and the next Brand Watch build carries it.
from collections import Counter
_g = Counter(re.findall(r'https://images\.squarespace-cdn\.com/content/v1/[^"\s?]*Partner\+Brands[^"\s?]*', s)).most_common(1)
try: _prev = json.load(open(R + 'config/brand-watch-codes.json')).get('image')
except Exception: _prev = None
image = _g[0][0] if _g else _prev
if not _g: print('brand_watch_codes: hub graphic NOT READ, keeping', _prev)
json.dump({'_about': 'Built by scripts/watch/brand_watch_codes.py from the live codes hub + config/code-truth.json. Do not hand-edit.', 'image': image, 'brands': out}, open(R + 'config/brand-watch-codes.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), 'brands written;', 'skipped:', skipped)
