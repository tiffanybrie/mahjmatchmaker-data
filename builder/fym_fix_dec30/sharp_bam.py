"""Sharp Table-view cuts for Bam Bird Boutique wooden racks (same ask as sharp_bb.py): the holed rack cut from the store's own
full-size top-down photo of each colour, 1500px wide. Adds its rows to config/fym-rack-sharp-dec30.json."""
import json, io, os, re, urllib.request
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'
# holed rack's box in each photo, as fractions of width / height (read by eye Dec 30)
BOX = {'Indigo': (231, 279, 121, 495), 'Slate Blue': (204, 249, 130, 477), 'Mulberry': (249, 297, 176, 549), 'Teal': (123, 169, 139, 491),
       'Pink': (236, 276, 138, 449), 'Dusty Lilac': (222, 264, 136, 470), 'Periwinkle': (227, 265, 168, 467), 'Lagoon': (134, 168, 195, 457)}


def get(u):
    u = 'https:' + u if u.startswith('//') else u
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()


p = json.loads(get('https://www.bambirdboutique.com/products/wooden-mahjong-rack-pusher-set.js'))
man = json.load(open(R + 'config/fym-rack-sharp-dec30.json'))
for v in p['variants']:
    if v['title'] not in BOX: continue
    u = v['featured_image']['src']
    im = Image.open(io.BytesIO(get(u + '&width=3200'))).convert('RGB'); W, H = im.size
    x0, x1, y0, y1 = BOX[v['title']]; tw, th = 390, 390 * H / W
    c = im.crop((int((x0 - 6) / tw * W), int((y0 - 8) / th * H), int((x1 + 6) / tw * W), int((y1 + 8) / th * H)))
    a = np.asarray(c).astype(int)
    m = ndi.binary_fill_holes(ndi.binary_opening(np.abs(a - 255).sum(2) > 30, iterations=2))
    cov = m.sum(0); cols = np.where(cov >= .8 * cov.max())[0]
    runs = np.split(cols, np.where(np.diff(cols) > 4)[0] + 1); run = max(runs, key=len)          # the rack, not the leaning pusher
    rc = m[:, run.min():run.max() + 1].sum(1); rows = np.where(rc >= .92 * rc.max())[0]
    m2 = np.zeros_like(m); m2[rows.min():rows.max() + 1, run.min():run.max() + 1] = m[rows.min():rows.max() + 1, run.min():run.max() + 1]
    m2 = ndi.binary_erosion(m2, iterations=3)
    out = c.convert('RGBA'); out.putalpha(Image.fromarray((m2 * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)))
    out = out.crop(out.getchannel('A').point(lambda q: 255 if q > 20 else 0).getbbox()).rotate(90, expand=True)
    assert out.width >= 1500, (v['title'], out.size)
    q = np.asarray(out).astype(int)                             # drop edge rows that are mostly pale background / shadow
    pale = (q[..., :3].min(2) > 150) & (q[..., :3].max(2) - q[..., :3].min(2) < 30) & (q[..., 3] > 128)
    bad = pale.sum(1) > .25 * out.width; n = len(bad); band = n // 6
    top = max([y + 1 for y in range(band) if bad[y]] or [0]); bot = min([y for y in range(n - band, n) if bad[y]] or [n])
    out = out.crop((0, top + (2 if top else 0), out.width, bot - (2 if bot < n else 0)))
    out = out.resize((1500, round(out.height * 1500 / out.width)), Image.LANCZOS)
    key = f"www.bambirdboutique.com/wooden-mahjong-rack-pusher-set?v={v['id']}"
    fn = 'builder/fym_fix_dec30/racks/bam_' + re.sub(r'\W+', '_', v['title']) + '.webp'
    out.save(R + fn, 'WEBP', quality=82, method=6); man[key] = fn; print(v['title'], out.size)
json.dump(man, open(R + 'config/fym-rack-sharp-dec30.json', 'w'), indent=0)
