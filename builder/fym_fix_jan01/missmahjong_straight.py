"""Every Miss Mahjong rack laid straight in Find Your Mat-ch (Tiffany Jan 1 2027 8:46pm "the tortoise rack needs to be fixed in find your match with this rack";
8:47pm "look at all of Miss Mahjong's other racks"). Picture only; colour readings untouched. Source: assets/racks/card strips. rackcolor.py applies them."""
import json, os, numpy as np
from PIL import Image
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'; O = R + 'builder/fym_fix_jan01/racks/'; p = R + 'config/fym-rack-color-jan01.json'; C = json.load(open(p))
S = {'blonde-tortoise-and-brass': 'blonde-tortoise--brass', 'blonde-tortoise-classic': 'blonde-tortoise', 'dark-tortoise-and-brass': 'brass--tortoise', 'dark-tortoise-classic': 'dark-tortoise-classic', 'jade-and-brass': 'jade--brass',
     'opal-and-brass': 'opal--brass', 'iridescent-opal-scalloped': 'scalloped-iridescent-opal', **{c + '-scalloped': c + '-scalloped' for c in ('chartreuse', 'pistachio', 'butter-yellow', 'peony', 'bombshell-pink', 'peach-sorbet', 'cornflower-blue')}}
for h, f in S.items():
    im = Image.open(R + f'assets/racks/card/miss-mahjong-{f}.png').convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()); b = 'mmstraight' + h.replace('-', ''); r = {'im': 'rk98' + b, 'picture_only': True}
    for t, w in (('sm', 360), ('hd', 900)): i = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); r[t] = f'{b}-{t}.webp'; i.save(O + r[t], 'WEBP', quality=88, method=6)
    a = np.asarray(im).reshape(-1, 4); a = a[a[:, 3] > 200][:, :3]; print(h, im.size, '#%02x%02x%02x' % tuple(int(v) for v in np.median(a, 0)))
    C['racks'][f'missmahjong.com/{h}-acrylic-racks'] = r
json.dump(C, open(p, 'w'), indent=1, ensure_ascii=False)
