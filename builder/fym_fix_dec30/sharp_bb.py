"""Sharp Table-view cut-outs for Bird & Bamboo racks (Tiffany Dec 29 8:43pm: the saved match card's racks are blurry).
The Table view drawing (D.tv.ro) was cut from the 420px deck image and the card draws it about 1,500px wide. The app already
holds the store's own 1000px image of each colour (hd/r*.json), so this re-cuts from THAT: store pixels for colour and light,
a smooth anti-aliased outline, 1500px wide. Usage: python3 sharp_bb.py <live tv.json> <live hd folder>
  -> writes builder/fym_fix_dec30/racks/<safe>.webp + config/fym-rack-sharp-dec30.json {key: file}"""
import sys, json, re, io, base64, os, hashlib
import numpy as np, cv2
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'
W_OUT = 1500


def cut(im):
    a = np.asarray(im.convert('RGBA')).copy()
    m = a[..., 3] > 128
    lab, n = ndi.label(m)
    m = ndi.binary_fill_holes(lab == 1 + int(np.argmax(ndi.sum(m, lab, range(1, n + 1)))))
    cov = m.sum(1)
    top = np.where(cov >= .9 * cov.max())[0].min()         # ragged partial rows: looser at the top (the sides slant there),
    bot = np.where(cov >= .975 * cov.max())[0].max()       # tighter at the bottom (a nick in the store image's corner)
    m[:top] = False; m[bot + 1:] = False
    m = ndi.binary_erosion(m, iterations=2)                # no pale photo edge
    # colour outside the outline <- nearest inside pixel, so resizing never pulls white into the edge
    _, (iy, ix) = ndi.distance_transform_edt(~ndi.binary_erosion(m, iterations=1), return_indices=True)
    rgb = Image.fromarray(a[..., :3][iy, ix])
    k = W_OUT / im.width
    size = (W_OUT, round(im.height * k))
    rgb = rgb.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    cs, _h = cv2.findContours(m.astype(np.uint8) * 255, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    poly = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 1.2, True).reshape(-1, 2).astype(float)
    ss = 4
    big = np.zeros((size[1] * ss, size[0] * ss), np.uint8)
    cv2.fillPoly(big, [np.round((poly + .5) * k * ss).astype(np.int32)], 255)
    al = Image.fromarray(big).resize(size, Image.LANCZOS)
    out = rgb.convert('RGBA'); out.putalpha(al)
    return out.crop(al.point(lambda v: 255 if v > 20 else 0).getbbox())


if __name__ == '__main__':
    tv = json.load(open(sys.argv[1])); tv = tv if 'ro' in tv else tv['tv']
    hdd = sys.argv[2]; H = json.load(open(hdd + '/index.json'))['r']
    od = R + 'builder/fym_fix_dec30/racks/'; os.makedirs(od, exist_ok=True)
    mf = R + 'config/fym-rack-sharp-dec30.json'
    man = json.load(open(mf)) if os.path.exists(mf) else {}; cache = {}
    for k, v in tv['ro'].items():
        if not k.startswith('bb:') or k not in H: continue
        m = re.search(r'width=%27(\d+)', v)
        w = int(m.group(1)) if m else Image.open(io.BytesIO(base64.b64decode(v.split(',', 1)[1]))).width
        if w >= 600: continue                              # the real-grain wood cuts stay as they are
        f = H[k]
        if f.startswith('file:data:'): b = base64.b64decode(f.split(',', 1)[1])
        else:
            cache.setdefault(f, json.load(open(hdd + '/' + f))); b = base64.b64decode(cache[f][k].split(',', 1)[1])
        src = Image.open(io.BytesIO(b))
        if src.width < 1000: continue
        fn = 'bb_' + re.sub(r'\W+', '_', k[3:]) + '.webp'
        cut(src).save(od + fn, 'WEBP', quality=82, method=6); man[k] = 'builder/fym_fix_dec30/racks/' + fn
    json.dump(man, open(R + 'config/fym-rack-sharp-dec30.json', 'w'), indent=0)
    print('sharp B&B racks', len(man))
