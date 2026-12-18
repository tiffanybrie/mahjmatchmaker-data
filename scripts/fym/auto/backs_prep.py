#!/usr/bin/env python3
"""TABLE VIEW WALLS BACKLOG, step 1 (docs/fym/BACKS-BACKLOG-PLAN.md "Each batch, every time" 1).
For every frozen-backlog set of the named brands (config/fym-backs-exceptions.json backlog), reads EVERY listing photo of the set's
own product (/products/<handle>.json) and draws one contact sheet per set: $WORK/backs/sheets/<slug>.jpg, photos labelled a, b, c ...
Full-size photos: $WORK/backs/img/<slug>/<letter>.jpg. List: $WORK/backs/cands.json.
The photo check (subagents, BACKS-CHECK-BRIEF.md) then writes $WORK/backs/decisions/<slug>.json; backs_build.py cuts the patches.
Usage: python3 scripts/fym/auto/backs_prep.py <live index.html> "Brand A" "Brand B" ...   |   <live index.html> slug:<slug> slug:<slug> ... (re-cut)"""
import os, sys, json, io, string
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from PIL import Image, ImageDraw

idx, brands = sys.argv[1], set(sys.argv[2:])
RECUT = [x for x in sys.argv[2:] if x.startswith('slug:')]   # re-cut named sets (bad patches), backlog or not: slug:<slug> ...
B = WORK + '/backs'; os.makedirs(B + '/sheets', exist_ok=True); os.makedirs(B + '/decisions', exist_ok=True)
EXC = jload(REPO + 'config/fym-backs-exceptions.json'); BL = EXC['backlog']
h, i, end, D = load(idx); SETS = {s['slug']: s for s in D['sets']}
if RECUT: BL = {x[5:]: {'brand': SETS[x[5:]]['maker'], 'name': SETS[x[5:]]['name']} for x in RECUT}; brands = {v['brand'] for v in BL.values()}
LET = string.ascii_lowercase
out = []
for slug, b in BL.items():
    if b['brand'] not in brands: continue
    s = SETS.get(slug); tk = s and s.get('tile'); t = D['tiles'].get(tk, {}) if tk else {}
    hh, hd = (tk.split('/', 1) if tk and '/' in tk and not tk.startswith('ret:') else (None, None))
    if hd: hd = hd.split('?')[0]
    row = {'slug': slug, 'brand': b['brand'], 'name': b.get('name') or (s or {}).get('name'), 'host': hh, 'handle': hd, 'photos': [], 'err': None}
    srcs = []
    try:
        if not hh: raise Exception('retired: no store listing')
        pj = None
        for H in (hh, nohost(hh) if hh.startswith('www.') else 'www.' + hh):
            try: pj = getjson(f'https://{H}/products/{hd}.json')['product']; row['host'] = H; break
            except Exception: pass
        if pj is None:   # handle changed: look the set up by name in the store's catalogue
            for pg in range(1, 9):
                ps = getjson(f'https://{hh}/products.json?limit=250&page={pg}')['products']
                if not ps: break
                m = [x for x in ps if x['title'].lower().startswith((row['name'] or '#').lower()) and 'tile' in x['title'].lower() and 'bag' not in x['title'].lower()]
                if m: pj = m[0]; row['handle'] = pj['handle']; row['note'] = 'listing moved to ' + pj['handle']; break
        if pj is None: raise Exception('listing gone (404) and no same-name tile listing in the store')
        srcs = [(im['src'], im['src'] + ('&' if '?' in im['src'] else '?') + 'width=1600') for im in pj.get('images', [])[:26]]
    except Exception as e:
        row['err'] = f'{type(e).__name__}: {e}'[:200]
        # no live listing: her own album page photos (mahjmatchmaker.com) + the photo the app already uses
        alb = (s or {}).get('album')
        if alb:
            try:
                import re as _re
                us = []
                for u in _re.findall(r'https://images\.squarespace-cdn\.com/content/[^"\s]+?\.(?:jpe?g|png|webp)', get(alb), _re.I):
                    if u not in us: us.append(u)
                srcs = [(u, u + '?format=1500w') for u in us[:20]]; row['from'] = 'album page ' + alb
            except Exception as e2: row['err'] += f' | album: {e2}'[:120]
        ap = REPO + (t.get('src') or '')
        if t.get('src') and os.path.isfile(ap): srcs.append(('repo:' + t['src'], 'file:' + ap))
    os.makedirs(f'{B}/img/{slug}', exist_ok=True)
    try:
        for k, (src, u) in enumerate(srcs[:26]):
            p = f'{B}/img/{slug}/{LET[k]}.jpg'
            if not os.path.exists(p):
                raw = open(u[5:], 'rb').read() if u.startswith('file:') else get(u, 60, binary=True)
                Image.open(io.BytesIO(raw)).convert('RGB').save(p, quality=90)
            row['photos'].append({'l': LET[k], 'src': src, 'size': Image.open(p).size})
    except Exception as e: row['err'] = (row['err'] or '') + f' | photos: {type(e).__name__}: {e}'[:200]
    out.append(row)
    n = len(row['photos'])
    if n:
        T = 360; cols = 4; rws = (n + cols - 1) // cols
        sh = Image.new('RGB', (cols * (T + 10) + 10, rws * (T + 34) + 10), 'white'); d = ImageDraw.Draw(sh)
        for k, ph in enumerate(row['photos']):
            im = Image.open(f"{B}/img/{slug}/{ph['l']}.jpg"); im.thumbnail((T, T))
            x, y = 10 + (k % cols) * (T + 10), 10 + (k // cols) * (T + 34)
            sh.paste(im, (x, y + 24)); d.text((x, y + 4), f"{ph['l']}  {ph['size'][0]}x{ph['size'][1]}", fill='black')
        sh.save(f'{B}/sheets/{slug}.jpg', quality=82)
    print(slug, n, row['err'] or '')
jsave(B + '/cands.json', out)
print(len(out), 'sets;', sum(1 for r in out if r['photos']), 'with photos')
