"""Swap the V1245PIN/ placeholder in the FYM 1.24.5 build for its pinned jsDelivr address. Usage: python3 pin123.py <index.html> <commit sha>"""
import sys, re
p, sha = sys.argv[1], sys.argv[2]; assert re.fullmatch(r'[0-9a-f]{40}', sha)
h = open(p).read(); n = h.count('V1245PIN/'); assert n > 0
h = h.replace('V1245PIN/', f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/site-app/fym-v124-8/'); open(p, 'w').write(h); print('pinned', n)
