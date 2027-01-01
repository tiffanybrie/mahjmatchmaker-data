"""Nine racks whose app picture was a store photo, a stack of racks or the wrong model (Main, Jan 1 2027; Tiffany 4:18pm asked for our
Find Your Mat-ch rack pictures to be checked against the real ones). Picture only: the rack's colour reading is not touched.
Every strip is the brand's own photo straightened. Usage: cleanracks.py <strip folder> ; then set 'cdn' on the new rows after the push."""
import json, os, sys
from PIL import Image
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'; L = sys.argv[1] + '/'; O = R + 'builder/fym_fix_jan01/racks/'
K = json.load(open(L + 'keys.json'))
S = {'w-sweet-jojo-cherry-stain': 's', 'w-sweet-jojo-dark-brown': 's', 'w-sweet-jojo-light-brown': 's', 'card-miss-mahjong-brass-tortoise': 's',
     'w-tigre-de-tartan-rich-raisin': 's', 'mahjmood': 'new', 'mmblonde': 'new', 'sblonde': 'new', 'stort': 'new'}
KEY = {'sblonde': 'sundayblonde', 'stort': 'sundaytort'}
p = R + 'config/fym-rack-color-jan01.json'; C = json.load(open(p))
for n, d in S.items():
    im = Image.open(f'{L}{d}/{n}.png').convert('RGBA'); im = im.rotate(180) if n == 'sblonde' else im
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()); b = 'clean' + n.replace('w-', '').replace('card-', '').replace('-', ''); r = {'im': 'rk98' + b, 'picture_only': True}
    for t, w in (('sm', 360), ('hd', 900)):
        i = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); r[t] = f'{b}-{t}.webp'; i.save(O + r[t], 'WEBP', quality=88, method=6)
    C['racks'][K[KEY.get(n, n)]] = r; print(K[KEY.get(n, n)][:70], im.size)
json.dump(C, open(p, 'w'), indent=1, ensure_ascii=False)
