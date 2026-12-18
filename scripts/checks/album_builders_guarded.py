#!/usr/bin/env python3
"""Every album page builder refuses launch wording at build time (Dec 18 errors C9). FAIL if a site/livepatch/*-album-*/build_block.py
does not call scripts/albums/evergreen.py guard(out) before it writes its code block. Exit 1 on FAIL.
usage: album_builders_guarded.py"""
import glob, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
bad = []
for f in sorted(glob.glob(R + 'site/livepatch/*-album-*/build_block.py')):
    s = open(f).read(); w = re.search(r"open\(HERE \+ '[^']+codeblock\.html', 'w'\)\.write\(", s); g = s.find('evergreen.guard') if 'evergreen.guard' in s else s.find('_eg.guard(out')
    if g < 0 or (w and g > w.start()): bad.append(os.path.relpath(f, R))
print(('ALBUM BUILDERS: FAIL, not guarded: ' + ', '.join(bad)) if bad else 'ALBUM BUILDERS: all guarded (evergreen.guard before the write)')
sys.exit(1 if bad else 0)
