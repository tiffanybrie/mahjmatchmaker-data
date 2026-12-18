"""FYM (Tiffany Dec 18 2026 6:27am): Table view walls for Miss Darling Tortoise were a lattice of tiny tiles: the wall patch was a
crop of a whole tray of tiles, not one back. Every live patch was looked at and scored (scripts/checks/wall_patch_check.py):
these five show several tiles. Their patch is removed so the wall is the set's plain back colour until a clean one-back patch
is cut (the backs job). Idempotent. usage: badpatches12526.py <index.html>"""
import sys, re
p = sys.argv[1]; s = open(p, encoding='utf-8').read(); n = 0
for sl in ('miss-miss-darling-tortoise', 'my-the-cafe-series-where-every-tile-is-a-treat', 'sunday-sunday-unlabeled-dragons',
           'averill-the-averill-christmas-gift-edition', 'mac-ember-fire-heirloom-collection-classic-ivory'):
    s, k = re.subn(r'("%s":\{"b":"#[0-9a-fA-F]{6}"),"p":"[^"]*patch-%s\.webp"' % (re.escape(sl), re.escape(sl)), r'\1', s); n += k
open(p, 'w', encoding='utf-8').write(s); print('badpatches12526: %d wall patch(es) removed' % n)
