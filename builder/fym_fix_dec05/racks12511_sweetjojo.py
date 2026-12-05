"""FYM 1.25.11 (Dec 5): Sweet Jojo Mahjong 7 wooden rack sets (racks + pushers + travel bag, $74.99 / $79.99).
Photo = the brand's listing photo 1 (4 racks on white), blue bag cropped off the bottom. Coloured racks: white background
flood-cut from the edges; WHITE racks keep the brand photo on white (rule 6b: a white rack that can't be cut cleanly).
c:false (several racks in one shot): no Table view overlay; checked all 5 listing photos per rack Dec 5: group shot, dimensions graphic, table lifestyle, feature graphic, no clean single rack. Usage: python3 racks12511_sweetjojo.py <build_dir> [--sheet out.jpg]"""
import sys, os, io, json, base64, re, subprocess
import numpy as np
from PIL import Image, ImageDraw
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
B = sys.argv[1]; P = B + '/index.html'; h = open(P).read()
i = h.index('const D=') + 8; D, end = json.JSONDecoder().raw_decode(h[i:]); end += i
R = D['racks']; TV = D['tv']
SPEC = [  # handle-prefix, name, rf, fin, len
 ('18in-white-wooden', 'White Wood 18"', ['neutral'], 'painted', 18.0),
 ('18in-dark-brown-wooden', 'Dark Brown Wood 18"', ['wood'], 'wood', 18.0),
 ('20in-black-wooden', 'Black Wood 20"', ['black'], 'painted', 20.0),
 ('20in-dark-brown-wooden', 'Dark Brown Wood 20"', ['wood'], 'wood', 20.0),
 ('20in-light-brown-wooden', 'Light Brown Wood 20"', ['wood'], 'wood', 20.0),
 ('20in-white-wooden', 'White Wood 20"', ['neutral'], 'painted', 20.0),
 ('cherry-stain-wooden', 'Cherry Stain Wood 20"', ['wood'], 'wood', 20.0)]
prods = json.load(open(REPO + 'assets/racks/sweetjojo/products.json'))
REF = 'sca_ref%3D12665306.DKXh0PCIjG055V'
def cut(im, white):
    W, H = im.size; a = np.asarray(im.convert('RGB')).astype(int)
    nonw = (a.min(axis=2) < 236); rows = nonw.sum(axis=1)
    # the bag is the lower block: find the widest empty band between racks and bag in the middle 40-75% of the height
    best = None; run = 0
    for y in range(int(H * .40), int(H * .78)):
        if rows[y] < 3: run += 1
        else:
            if run > 6 and (best is None or run > best[1]): best = (y - run, run)
            run = 0
    y1 = best[0] + best[1] // 2 if best else int(H * .58)
    im = im.crop((0, 0, W, y1)); a = np.asarray(im.convert('RGB')).astype(int); nonw = (a.min(axis=2) < 236)
    ys, xs = np.where(nonw); pad = 14
    box = (max(0, xs.min() - pad), max(0, ys.min() - pad), min(W, xs.max() + pad), min(y1, ys.max() + pad)); im = im.crop(box)
    if white: return im.convert('RGB'), None
    rgba = im.convert('RGBA'); c3 = np.asarray(im.convert('RGB')).astype(int)
    # Dec 5: flood from the corners left white slivers under every rack on navy (shadow lines fence them in). Global mask instead:
    # every near-white / light-grey low-saturation area bigger than 120px goes (small specular highlights on the wood stay).
    from scipy import ndimage
    wm = (c3.min(axis=2) > 150) & ((c3.max(axis=2) - c3.min(axis=2)) < 26)
    lab, nl = ndimage.label(wm); sizes = ndimage.sum(wm, lab, range(1, nl + 1)); bg = np.isin(lab, [j + 1 for j, z in enumerate(sizes) if z > 120])
    arr = np.asarray(rgba).copy(); arr[bg, 3] = 0
    # defringe: shadow-tolerant flood (thresh 95) + 2px erode of the alpha edge (Dec 5: thresh 26 left a white shadow halo on navy)
    for _ in range(2):
      al = arr[:, :, 3]; e = al.copy(); e[1:, :] = np.minimum(e[1:, :], al[:-1, :]); e[:-1, :] = np.minimum(e[:-1, :], al[1:, :]); e[:, 1:] = np.minimum(e[:, 1:], al[:, :-1]); e[:, :-1] = np.minimum(e[:, :-1], al[:, 1:]); arr[:, :, 3] = e
    solid = arr[arr[:, :, 3] > 0][:, :3]; hx = '#%02x%02x%02x' % tuple(int(v) for v in np.median(solid, axis=0))
    return Image.fromarray(arr, 'RGBA'), hx
IMG = {}; sheet = []; n = 0
for pre, name, rf, fin, ln in SPEC:
    p = next(x for x in prods if x['handle'].startswith(pre)); hd = p['handle']; k = 'sweetjojomahjong.com/' + hd
    src = REPO + f'assets/racks/sweetjojo/{pre}.jpg'; im = Image.open(src); white = rf == ['neutral']
    out, hx = cut(im, white); hx = hx or '#f1f1ef'
    if out.width > 700: out = out.resize((700, round(out.height * 700 / out.width)), Image.LANCZOS)
    b = io.BytesIO(); out.save(b, 'WEBP', quality=84, method=6); key = 'rk12511sj' + str(n); n += 1
    IMG[key] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(); sheet.append((name, out))
    price = float(p['variants'][0]['price'])
    R[k] = {'n': 'Sweet Jojo ' + name, 'bn': 'Sweet Jojo Mahjong', 'b': 'Sweet Jojo Mahjong',
            'u': f'https://sweetjojomahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2F{hd}%3F{REF}', 'u0': f'https://sweetjojomahjong.com/products/{hd}',
            'dc': 'https://mahjmatchmaker.com/sweet-jojo-mahjong-discount-code', 'pa': True, 'nc': False, 'rt': False, 'c': False, 'ml': False, 'sk': False,
            'hx': hx, 'rf': rf + (['white'] if white else []), 'rs': {rf[0]: 1.6}, 'pq': 4, 'len': ln, 'add': 'dec05-v12511', 'im': key}
    if white: R[k]['wh'] = 1   # QA Dec 5: white racks must sit in the White rack filter (rf neutral+white, wh:1) like the other 25 white racks
    TV.setdefault('fin', {})[k] = [fin]; TV.setdefault('rt', {})[k] = fin
    TV.setdefault('price', {})[k] = [price, round(price * .9, 2), 1]
    print(name, hx, out.size, price, 'avail', any(v['available'] for v in p['variants']))
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[end:]
mark = '<!--racks12511-->'
if mark in h: a0 = h.index(mark); a1 = h.index('</script>', a0) + 9; h = h[:a0] + h[a1:]
a = [m.group(0) for m in re.finditer(r'<script src="[^"]*thumbs\d*\.js"></script>', h)][-1]
h = h.replace(a, a + mark + '<script>window.IMG=Object.assign(window.IMG||{},' + json.dumps(IMG, separators=(',', ':')) + ');</script>', 1)
open(P, 'w').write(h)
if '--sheet' in sys.argv:
    S = Image.new('RGB', (2 * 720, len(sheet) * 260), 'white'); d = ImageDraw.Draw(S); d.rectangle((720, 0, 1440, S.height), fill=(5, 30, 70))
    for j, (nm, o) in enumerate(sheet):
        t = o.copy(); t.thumbnail((680, 240))
        for x0 in (20, 740):
            if t.mode == 'RGBA': S.paste(t, (x0, j * 260 + 10), t)
            else: S.paste(t, (x0, j * 260 + 10))
    S.save(sys.argv[sys.argv.index('--sheet') + 1], quality=85)
print('racks12511: added', n)
