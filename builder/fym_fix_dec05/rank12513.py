"""FYM 1.25.13 (copy of rank12512.py; copy of rank1233.py). FYM 1.23.3 (copy of builder/fym_fix_nov29/rank1232.py). No new mats in 1.23.3: colour-ranks the two OMM mats that came in with the r2-nov23 preview (Lily, Starling; gate [107] found them appended to the tail of every set). FYM 1.23: colour-rank ONLY the 1.23 adds (add == 'nov17-v123') with builder/fym_fix_oct30/v104rank.py. v104rank's own STUCK test
(TAIL=130 positions from the end) would miss part of a 225-mat append and would also move older tail mats; this runs the same code with
STUCK = the new mats and nothing else, so every existing position stays as it is. Usage: python3 rank123.py <build_dir>"""
import sys, os
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
path = R + '/builder/fym_fix_oct30/v104rank.py'; src = open(path).read()
a = "STUCK = {OI[k] for k, m in M.items() if not m.get('hid') and seen[k] and tail[k] <= TAIL}"; assert src.count(a) == 1
src = src.replace(a, "STUCK = {OI[k] for k, m in M.items() if not m.get('hid') and m.get('add') in ('dec06-v12513',)}")
b = 'STUCK |= _blk'; assert src.count(b) == 1; src = src.replace(b, '_blk = set()')
exec(compile(src, path, 'exec'), {'__file__': path, '__name__': '__main__'})
# 1.23.3: faces|backs split sets added in this release (YMI) get the back-weighted ranking + s.bsw (gate [76]); only those sets.
import json, subprocess
_h = open(sys.argv[1] + '/index.html').read(); _i = _h.index('const D=') + 8; _D, _ = json.JSONDecoder().raw_decode(_h[_i:])
_sl = [s['slug'] for s in _D['sets'] if (_D['tiles'].get(s['tile']) or {}).get('add') == 'dec06-v12513' and _D['tiles'][s['tile']].get('split')]
if _sl: subprocess.run([sys.executable, R + '/builder/fym_fix_oct25/v95_matrank.py', sys.argv[1], '--only', ','.join(_sl)], check=True); print('v95 back ranking for', _sl)
