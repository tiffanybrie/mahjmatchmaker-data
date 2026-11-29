"""Nov 29 2026 (Tiffany 3:16am): add ONE card (The Mahjong House Deco Deep & Gold, pattern side) to Deco Indigo / Mulberry / Lagoon.
Adds the mat to scripts/albumcard/specs/deco-<x>_nov07.json at the album position, builds ONLY that card with deco_build.py (ONLY env) + gen2.py,
inserts its manifest entry at the same position and copies the card into assets/cards/deco-<x>/. Existing cards are not rebuilt.
Usage: python3 deco_card_add.py <indigo|mulberry|lagoon> <position, 1-based among current cards>"""
import json, sys, os, subprocess, shutil
R = '/home/claude/mahjmatchmaker-data/'
alb, pos = sys.argv[1], int(sys.argv[2]); KEY = f'deco-{alb}'
NAME = 'Deco Deep & Gold (Pattern Side)'; BRAND = 'The Mahjong House'
SP = R + f'scripts/albumcard/specs/{KEY}_nov07.json'; A = json.load(open(SP))
entry = {'group': 'yours', 'name': NAME, 'brand': BRAND, 'img': 'assets/colorcards/deco/mats/the-mahjong-house-deco-deep-gold-pattern.jpg',
         'why': "Your pick (Nov 29): the pattern side of The Mahjong House's double-sided Deco Deep & Gold mat. Gold art-deco fans on deep teal, echoing the gold motif on the Deco tile backs.",
         'retired': False, 'fym': 'themahjonghouse.com/tmh-rbtm1?side=pattern', 'lowres': False, 'holiday': False, 'her_pick': True,
         'url': 'https://themahjonghouse.com/products/tmh-rbtm1?im_ref=Qjhyn8Wv2xyZWruWQj1TdzyVUkrRyLQ1IVQtVs0&sharedid=&irpid=2340682&irgwc=1&afsrc=1', 'partner': False}
if not any(m['name'] == NAME for m in A['mats']): A['mats'].append(entry); json.dump(A, open(SP, 'w'), indent=1, ensure_ascii=False)
W = f'/tmp/deco_add_{alb}'; shutil.rmtree(W, ignore_errors=True)
subprocess.run([sys.executable, R + 'scripts/albumcard/specs/deco_build.py', KEY, W], check=True, env={**os.environ, 'ONLY': NAME})
out = f'/tmp/deco_add_{alb}_cards'; shutil.rmtree(out, ignore_errors=True)
subprocess.run([sys.executable, R + 'scripts/albumcard/gen2.py', W + '/spec.json', out], check=True)
new = json.load(open(W + '/manifest.json'))['cards'][0]
MP = R + f'assets/cards/{KEY}/manifest.json'; M = json.load(open(MP))
M['cards'] = [c for c in M['cards'] if c['mat'] != NAME]
M['cards'].insert(pos - 1, new)
for i, c in enumerate(M['cards']): c['order'] = i + 1
shutil.copy(f"{out}/{new['file']}", R + f"assets/cards/{KEY}/{new['file']}")
json.dump(M, open(MP, 'w'), indent=1, ensure_ascii=False)
print(KEY, 'card', new['file'], 'racks', new['racks'], new['mat_racks'], 'cards now', len(M['cards']))
