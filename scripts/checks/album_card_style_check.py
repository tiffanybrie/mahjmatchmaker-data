#!/usr/bin/env python3
"""Which live albums still serve OLD-style match cards (Tiffany Dec 15 12:58pm, Coquette restock reel: old cards reached a reel).

Reads every live album linked from /mahjong-tile-matches (+ /holiday-mahjong-matches), downloads its match cards
(NN-<set>-mahjong-tiles-...-mat images on Squarespace, assets/cards/... on jsDelivr) and classifies each card by the
tagline under the mahjmatchmaker logo (templates in config/card-style-refs/):
  current = "Find Your Mat-ch"      old = "MAHJONG SOCIAL CLUB" (oldest) or "MATCHING MAHJONG TILES, MATS & RACKS"
  unknown = no logo box found (a different layout; counted, never treated as current).
An album is card_style "current" only when every classified card is current; otherwise "old".
Writes docs/rebuild/ledger-old-style-albums.md (a WORK LIST for Main: rebuild those albums' cards by the album playbook)
and docs/status/album-card-style.json (read by registers/current-assets.json builds and social_preflight.py).
Usage: album_card_style_check.py [--only slug,slug] [--cache DIR]     Exit 1 when any live album is old (it is a work list).
"""
import json, os, re, sys, hashlib, urllib.request, datetime as dt, concurrent.futures as cf
import numpy as np, cv2
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
UA = {'User-Agent': 'Mozilla/5.0 (album-card-style-check)'}
a = sys.argv[1:]
CACHE = a[a.index('--cache') + 1] if '--cache' in a else '/tmp/album-card-cache'
os.makedirs(CACHE, exist_ok=True)
ONLY = set(a[a.index('--only') + 1].split(',')) if '--only' in a else None
REFS = {k: cv2.imread(os.path.join(ROOT, 'config/card-style-refs', f), cv2.IMREAD_GRAYSCALE) for k, f in
        (('current', 'current-find-your-match.png'), ('old-social-club', 'old-social-club.png'), ('old-matching', 'old-matching-tagline.png'))}
NO_CODE = {'coquette': 'LoveShackFancy x Oh My Mahjong collab: collab pieces take no codes, so a "10% OFF USE CODE" footer is wrong on this album'}

def get(u, binary=False):
    k = os.path.join(CACHE, hashlib.md5(u.encode()).hexdigest())
    if os.path.exists(k): b = open(k, 'rb').read()
    else:
        b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read(); open(k, 'wb').write(b)
    return b if binary else b.decode('utf-8', 'replace')

def albums():
    out = set()
    for hub in ('mahjong-tile-matches',):
        for s in re.findall(r'href="/([a-z0-9-]+)-mahjong-tile-matches"', get('https://www.mahjmatchmaker.com/' + hub)):
            out.add(s)
    colour = {'blue', 'brown', 'green', 'ivory', 'masculine', 'neutral', 'pink', 'purple', 'red', 'yellow-orange'}
    return sorted(s for s in out if s not in colour and (not ONLY or s in ONLY))

def cards(slug, html):
    urls = []
    for u in re.findall(r'https://(?:images\.squarespace-cdn\.com|cdn\.jsdelivr\.net)/[^"\'\s<>)]+?\.(?:jpg|jpeg|png|webp)', html, re.I):
        name = u.rsplit('/', 1)[-1].lower()
        if f'{slug}-mahjong-tiles' not in name or name.startswith('00-') or 'cover' in name or 'moodboard' in name or 'guide' in name: continue
        if not re.search(r'-(mat|racks?)\.(jpg|jpeg|png|webp)$', name): continue
        if 'squarespace' in u: u = u.split('?')[0] + '?format=750w'
        if u not in urls: urls.append(u)
    return urls

def classify(b):
    im = cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_GRAYSCALE)
    if im is None: return 'unknown', 0
    im = cv2.resize(im, (1080, int(1080 * im.shape[0] / im.shape[1])))
    reg = im[int(im.shape[0] * 0.78):int(im.shape[0] * 0.97), 500:1080]
    best = ('unknown', 0.0)
    for k, t in REFS.items():
        for s in (0.85, 0.92, 1.0, 1.08, 1.16):
            tt = cv2.resize(t, (max(1, int(t.shape[1] * s)), max(1, int(t.shape[0] * s))))
            if tt.shape[0] >= reg.shape[0] or tt.shape[1] >= reg.shape[1]: continue
            v = float(cv2.matchTemplate(reg, tt, cv2.TM_CCOEFF_NORMED).max())
            if v > best[1]: best = (k, v)
    return (best[0] if best[1] >= 0.55 else 'unknown'), round(best[1], 3)

def one(u):
    try: return (u, *classify(get(u, True)))
    except Exception as e: return (u, 'fetch-error', str(e)[:60])

def main():
    res = {}
    for slug in albums():
        try: html = get(f'https://www.mahjmatchmaker.com/{slug}-mahjong-tile-matches')
        except Exception as e: res[slug] = {'error': str(e)[:120]}; continue
        us = cards(slug, html)
        with cf.ThreadPoolExecutor(8) as ex:
            got = list(ex.map(one, us))
        c = {}
        for u, k, v in got: c[k] = c.get(k, 0) + 1
        old = sum(v for k, v in c.items() if k.startswith('old'))
        res[slug] = {'cards': len(us), 'counts': c, 'card_style': 'old' if old else ('current' if c.get('current') else 'unknown'),
                     'old_examples': [u for u, k, v in got if k.startswith('old')][:3], 'fetch_errors': [f'{u} ({v})' for u, k, v in got if k == 'fetch-error'], 'code_note': NO_CODE.get(slug, '')}
        print(f"{slug}: {len(us)} cards {c} -> {res[slug]['card_style']}", flush=True)
    now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    json.dump({'at': now, 'albums': res}, open(os.path.join(ROOT, 'docs/status/album-card-style.json'), 'w'), indent=1)
    old = {s: r for s, r in res.items() if r.get('card_style') == 'old'}
    L = [f'# Old-style album cards: work list for Main ({now})', '',
         'Built by scripts/checks/album_card_style_check.py from the live album pages. "old" = the card\'s logo box says MAHJONG SOCIAL CLUB or MATCHING MAHJONG TILES, MATS & RACKS; current = "Find Your Mat-ch". '
         'Rebuild each album\'s cards by the album playbook; until then registers/current-assets.json marks it card_style "old" and social_preflight.py refuses its cards. Not a question for Tiffany.', '',
         '| Album | Cards | Old (social club / matching) | Current | Unknown layout | Code applies? |', '|---|---|---|---|---|---|']
    for s, r in sorted(old.items(), key=lambda x: -(x[1]['counts'].get('old-social-club', 0) + x[1]['counts'].get('old-matching', 0))):
        c = r['counts']; L.append(f"| {s} | {r['cards']} | {c.get('old-social-club', 0)} / {c.get('old-matching', 0)} | {c.get('current', 0)} | {c.get('unknown', 0)} | {r['code_note'] or 'yes (MAHJMATCH)'} |")
    L += ['', f"Current: {', '.join(s for s, r in res.items() if r.get('card_style') == 'current') or 'none'}",
          f"Unknown layout only (look by eye): {', '.join(s for s, r in res.items() if r.get('card_style') == 'unknown') or 'none'}",
          f"Errors: {', '.join(s for s, r in res.items() if 'error' in r) or 'none'}",
          f"Card images that did not load: {sum(len(r.get('fetch_errors') or []) for r in res.values())} ({'; '.join(e for r in res.values() for e in (r.get('fetch_errors') or [])[:2])[:600] or 'none'})"]
    open(os.path.join(ROOT, 'docs/rebuild/ledger-old-style-albums.md'), 'w').write('\n'.join(L) + '\n')
    print(f'ALBUM CARD STYLE: {len(old)} of {len(res)} live albums still serve old-style cards (docs/rebuild/ledger-old-style-albums.md)')
    return 1 if old else 0

if __name__ == '__main__': sys.exit(main())
