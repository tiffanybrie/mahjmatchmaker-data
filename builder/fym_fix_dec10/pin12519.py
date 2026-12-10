"""FYM 1.25.19: swap the V12519PIN/ (jsDelivr) and V12519RAW/ (raw GitHub) placeholders of CFG.rkb for the commit that holds
site-app/fym-v125-19/c/rk.json on fym-site-preview (the rankings without the hidden twins).
Usage: python3 pin12519.py <index.html> <assets commit sha>"""
import sys, re
p, sha = sys.argv[1], sys.argv[2]; assert re.fullmatch(r'[0-9a-f]{40}', sha)
JD = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/site-app/fym-v125-19/'
RW = f'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/{sha}/site-app/fym-v125-19/'
h = open(p).read(); n, nr = h.count('V12519PIN/'), h.count('V12519RAW/'); assert n > 0 and nr > 0
open(p, 'w').write(h.replace('V12519PIN/', JD).replace('V12519RAW/', RW)); print('pinned', n, '+ raw', nr, '->', sha)
