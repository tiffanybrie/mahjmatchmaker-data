"""FYM 1.25.21: swap the V12521PIN/ (jsDelivr) and V12521RAW/ (raw GitHub) placeholders of CFG.rkb for the commit that holds
site-app/fym-v125-21/c/rk.json on fym-site-preview (the rankings without the hidden twins).
Usage: python3 pin12521.py <index.html> <assets commit sha>"""
import sys, re
p, sha = sys.argv[1], sys.argv[2]; assert re.fullmatch(r'[0-9a-f]{40}', sha)
JD = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/site-app/fym-v125-21/'
RW = f'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/{sha}/site-app/fym-v125-21/'
h = open(p).read(); n, nr = h.count('V12521PIN/'), h.count('V12521RAW/'); assert n > 0 and nr > 0
open(p, 'w').write(h.replace('V12521PIN/', JD).replace('V12521RAW/', RW)); print('pinned', n, '+ raw', nr, '->', sha)
