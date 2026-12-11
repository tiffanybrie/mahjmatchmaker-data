#!/usr/bin/env python3
"""Dec 11 2026: the Goat album is MATS ONLY, NO RACKS (oversized birchwood tiles do not fit OMM racks; lead's launch order).
Run after build_block.py: strips every rack line, the rack note and rack wording from year-of-the-goat-codeblock.html."""
import re, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'year-of-the-goat-codeblock.html')
h = open(P, encoding='utf-8').read(); n0 = len(h)
h = re.sub(r'<div class="mm3-rk"[^>]*>.*?</div>', '', h, flags=re.S)           # per-card "Match the tiles: <racks>"
h = re.sub(r'<p class="mm3-rk-note".*?</p>', '', h, flags=re.S)                # About racks note
h = h.replace('<h2>Colors &amp; racks</h2>', '<h2>Colors</h2>')
h = re.sub(r" My Fair Mahjong's Macaron Purple and Miss Mahjong's Cornflower Blue Scalloped racks pick up the lilac and blue in the faces\.", '', h)
h = h.replace(', with rack and mat matches', ', with mat matches')
h = h.replace(', each with rack picks and a link to shop', ', each with a link to shop')
h = h.replace('5 for the holidays, each with rack picks', '5 for the holidays, each with a link to shop')
h = h.replace(', with rack picks.', '.')
open(P, 'w', encoding='utf-8').write(h)
left = [m.group(0) for m in re.finditer(r'.{60}\bracks?\b.{40}', re.sub(r'<style.*?</style>', '', h, flags=re.S), re.I)]
print('bytes', n0, '->', len(h), 'rack mentions left:', len(left)); [print('  ', x) for x in left]
