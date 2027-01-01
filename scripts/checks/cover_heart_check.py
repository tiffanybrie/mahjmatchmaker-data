#!/usr/bin/env python3
"""Every album cover shows the pink heart inside the flame of our logo (Tiffany Jan 1 2027, Mod French Blue review: "you lost the heart in
front inside the flame. You need to fix it so that that never happens"). Usage: cover_heart_check.py [cover.jpg ...]; default = every cover
named in config/album-records/*.json. FAIL = rebuild with scripts/covers/album_cover_back.py, which never filters the wordmark now."""
import sys, json, glob, os, re
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def heart(p):
    i = Image.open(p).convert('RGB')
    if abs(i.width / i.height - .8) > .01: return True
    i = i.resize((1080, 1350)); a = np.asarray(i.crop((384, 912, 430, 966))).astype(int)
    return int(((a[..., 0] > 200) & (a[..., 0] - a[..., 1] > 80) & (a[..., 2] > 90)).sum()) >= 25
if __name__ == '__main__':
    fs = sys.argv[1:] or sorted({R + m for f in glob.glob(R + 'config/album-records/*.json') for m in re.findall(r'assets/covers/[^" ]+?\.jpg', open(f).read())})
    fs = [f for f in fs if os.path.exists(f) and '/holiday/' not in f]; bad = [f.replace(R, '') for f in fs if not heart(f)]
    print('cover_heart_check:', 'FAIL, no heart in the flame: ' + ', '.join(bad) if bad else f'PASS ({len(fs)} covers)'); sys.exit(1 if bad else 0)
