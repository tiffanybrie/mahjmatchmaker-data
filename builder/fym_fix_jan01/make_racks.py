"""Rack pictures for rackcolor.py (Tiffany Jan 1 2027 3:30 + 3:33pm). Usage: make_racks.py <folder with the live 900-1000px pictures>"""
import sys, os, json, numpy as np
from PIL import Image
from skimage import color
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'; sys.path.insert(0, R + 'builder')
L = sys.argv[1] + '/'; O = R + 'builder/fym_fix_jan01/racks/'; WAVY = 'peacelovemahjong.com/wavy-mahjong-rack-pusher-set-chartrusse'
def paint(src, hx):
    # the paint sample's colour with the rack's own ledge and shadow kept, shadows warm (never grey)
    a = np.asarray(src).astype(float); l = a[..., :3] @ [.299, .587, .114] / 255; ref = np.median(l[a[..., 3] > 128]); t = np.array([int(hx[i:i + 2], 16) for i in (1, 3, 5)]) / 255.
    d = np.clip((ref - l) / ref, 0, .45)[..., None] * np.array([.55, .62, .78]); hi = np.clip(l / ref - 1, 0, 1)[..., None] * .6
    c = t * (1 - d); c = c + (1 - c) * hi
    return Image.fromarray(np.dstack([np.clip(c, 0, 1) * 255, a[..., 3]]).astype('uint8'))
hexes = {x['name']: x['hex'] for x in json.load(open(R + 'builder/bbracks.json'))}
med = lambda im: np.median(np.asarray(im.convert('RGBA')).reshape(-1, 4)[np.asarray(im.convert('RGBA')).reshape(-1, 4)[:, 3] > 200][:, :3], 0)
out = {}
def save(key, name, im, tv=None):
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()); r = {}
    for t, w in (('sm', 360), ('hd', 900)):
        i = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); f = f'{name}-{t}.webp'; i.save(O + f, 'WEBP', quality=88, method=6); r[t] = f
    if tv is not None: tv.save(O + name + '-tv.webp', 'WEBP', quality=84, method=6); r['tv'] = name + '-tv.webp'
    r['hx'] = '#%02x%02x%02x' % tuple(int(v) for v in med(im)); out[key] = r; print(key, r['hx'], im.size)
def strip(im, w=1500): return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
for c, n in (('Chartreuse', 'plmchartreusestore'), ('Red', 'plmredstore')):
    im = Image.open(R + f'assets/racks/card/peace-love-mahjong-{c.lower()}.png').convert('RGBA'); im = im.crop(im.getbbox()); save('plm:' + c, n, im, strip(im))
w = Image.open(L + 'peacelovemahjong_com_wavy_mahjong_rack_pusher_set_chartrusse.png').convert('RGBA')
ph = np.asarray(Image.open(L + 'wavyphoto.png').convert('RGB')).reshape(-1, 3); ph = ph[(ph.max(1).astype(int) - ph.min(1) > 60) & (ph.max(1) > 190)]; target = np.median(ph, 0); print('wavy store photo', target)
a = np.asarray(w); lab = color.rgb2lab(a[..., :3] / 255.); lab += color.rgb2lab((target / 255.).reshape(1, 1, 3)) - color.rgb2lab((med(w) / 255.).reshape(1, 1, 3))
save(WAVY, 'plmwavychartreusestore', Image.fromarray(np.dstack([(np.clip(color.lab2rgb(lab), 0, 1) * 255).astype('uint8'), a[..., 3]])))
for c in ('Cream', 'White', 'Almond'):
    src = Image.open(L + 'bb_Cream.png').convert('RGBA'); tv = Image.open(R + 'builder/fym_fix_dec30/racks/bb_Cream.webp').convert('RGBA')   # one master: same rack photo, neutral light
    save('bb:' + c, 'bb' + c.lower() + 'paint', paint(src, hexes[c]), paint(tv, hexes[c]))
json.dump({'_about': 'Tiffany Jan 1 2027 3:30pm: Peace Love racks in Peace Love\'s own photo colour; 3:33pm: Bird & Bamboo off-whites drawn grey, now the painted sample colour. Applied by builder/fym_fix_jan01/rackcolor.py', 'racks': out}, open(R + 'config/fym-rack-color-jan01.json', 'w'), indent=1)
