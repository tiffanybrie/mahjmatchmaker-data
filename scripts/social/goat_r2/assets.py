#!/usr/bin/env python3
"""Year of the Goat launch kit, ROUND 2 (Tiffany's Dec 10 3:29pm + 3:44pm voice feedback, docs/social/year-of-the-goat-feedback-dec10.md).
Step 1: cut every picture the round-2 carousel, story, middle post, reel and site pieces need, from the brands' OWN photos.
  - tile faces: each tile cut from Oh My Mahjong's 3,948px faces layout (08-Tile_Yoga_a.jpg), rounded, never redrawn
  - side view (the dovetail joint): Oh My Mahjong's perspective photo (11-Tile_Yoga_c.jpg)
  - the wall: Oh My Mahjong's single row of 14 tiles (12-Tile_Yoga_d.jpg), levelled. A wall is ONE line of tiles.
  - chest, drawers, die: Oh My Mahjong's photos
  - racks: the three brands' own product photos (Oh My Mahjong Pink Quartz 18.5in, My Fair Mahjong Macaron Purple 20in,
    Miss Mahjong Cornflower Blue Scalloped 20in). Photos are shown as photos, never stretched into a strip (the warped look).
  - mats: every mat of the album as a FULL mat square, in her order (album spec), with current / retired from the manifest
Out: assets/social/year-of-the-goat-launch/r2/  (+ r2/data.json)
Usage: python3 scripts/social/goat_r2/assets.py"""
import os, json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageChops
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
KEY = 'year-of-the-goat'; A = R + f'assets/social/{KEY}-launch/r2/'; L = R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/'
for d in ('t', 'm', 'p', 'fym'): os.makedirs(A + d, exist_ok=True)
CACHE = os.environ.get('GOAT_CACHE', '/home/claude/goat4/cache/'); os.makedirs(CACHE + 'c', exist_ok=True)   # match cards resized for the builders: scratch, never committed (they are copies of assets/cards)
SRC_RACKS = os.environ.get('GOAT_RACKS', '/home/claude/goat4/racks/'); SRC_FYM = os.environ.get('GOAT_FYM', '/home/claude/goat4/fym/shots/')

def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), rad, fill=255)
    im = im.convert('RGBA'); im.putalpha(m); return im

# ---------- 1. tile faces ----------
FA = Image.open(L + '08-Tile_Yoga_a.jpg').convert('RGB')
X0, Y0, PW, PH, TW, TH = 571, 1138, 280.3, 372.6, 264, 356   # measured on the photo: tile 264x356, pitch 280.3 x 372.6
def tile(c, r, name, w=360):
    x, y = X0 + PW * c + (7 if c == 9 else 0), Y0 + PH * r; ins = 3
    im = FA.crop((round(x + ins), round(y + ins), round(x + TW - ins), round(y + TH - ins)))
    im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
    rounded(im, round(w * .10)).save(A + f't/{name}.png'); return name
T = {}
for i in range(9): T[f'dot-{i+1}'] = tile(i, 0, f'dot-{i+1}'); T[f'bam-{i+1}'] = tile(i, 1, f'bam-{i+1}'); T[f'crak-{i+1}'] = tile(i, 2, f'crak-{i+1}')
for i in range(8): tile(i, 3, f'flower-{i+1}')
for i, n in enumerate('NEWS'): tile(i, 4, f'wind-{n.lower()}')
for i in range(5): tile(4 + i, 4, f'joker-{i+1}')
tile(9, 0, 'dragon-soap'); tile(9, 1, 'dragon-green'); tile(9, 2, 'dragon-red')
# one birchwood back, from the approved backs photo (5 x 5 backs)
BK = Image.open(R + 'assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-backs-5x5@2x.jpg').convert('RGB'); bw, bh = BK.width / 5, BK.height / 5
for i in range(5):
    b = BK.crop((round(bw * 2 + 6), round(bh * i + 6), round(bw * 3 - 6), round(bh * (i + 1) - 6))).resize((360, 477), Image.LANCZOS); rounded(b, 30).save(A + f't/back-{i+1}.png')

# ---------- 2. side view, wall, chest, drawers, die ----------
YC = Image.open(L + '11-Tile_Yoga_c.jpg').convert('RGB')
YC.crop((1130, 2150, 3130, 3650)).resize((1600, 1200), Image.LANCZOS).save(A + 'p/side-view.jpg', quality=93)          # the front row + the loose joker: acrylic top, birchwood back, dovetail joint
YC.crop((1700, 2050, 3000, 3350)).resize((1300, 1300), Image.LANCZOS).save(A + 'p/side-view-sq.jpg', quality=93)
YC.crop((0, 560, 4392, 3700)).resize((2196, 1570), Image.LANCZOS).save(A + 'p/tiles-persp.jpg', quality=92)
YD = Image.open(L + '12-Tile_Yoga_d.jpg').convert('RGB')
lv = YD.rotate(-25.8, resample=Image.BICUBIC, expand=True, fillcolor=(255, 255, 255))
bb = ImageChops.difference(lv, Image.new('RGB', lv.size, (255, 255, 255))).convert('L').point(lambda v: 255 if v > 14 else 0).getbbox()
lv = lv.crop((bb[0] - 30, bb[1] - 30, bb[2] + 30, bb[3] + 30)); lv.thumbnail((2400, 2400), Image.LANCZOS); lv.save(A + 'p/wall.jpg', quality=93)
def white_cut(src, out, size, thr=246, feather=1.2, keep_inside=True):
    """cut a studio photo off its white background (flood from the border, so white INSIDE the object stays)"""
    from PIL import ImageFilter
    im = Image.open(src).convert('RGB'); im.thumbnail((size, size), Image.LANCZOS); a = np.asarray(im).astype(int)
    white = (a.min(2) >= thr) & ((a.max(2) - a.min(2)) < 12)
    seed = Image.fromarray((white * 255).astype('uint8')).copy(); ImageDraw.floodfill(seed, (2, 2), 128); ImageDraw.floodfill(seed, (im.width - 3, 2), 128)
    ImageDraw.floodfill(seed, (2, im.height - 3), 128); ImageDraw.floodfill(seed, (im.width - 3, im.height - 3), 128)
    bg = np.asarray(seed) == 128
    al = Image.fromarray(((~bg) * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(feather))
    im = im.convert('RGBA'); im.putalpha(al); bb = im.getbbox(); im = im.crop(bb); im.save(out); return im
white_cut(L + '03-Tile_Yoga_Top.jpg', A + 'p/chest-open.png', 1800)
white_cut(L + '02-Tile_Yoga_e.jpg', A + 'p/chest-closed.png', 1400)
white_cut(L + '10-YOG_GoatSide.jpg', A + 'p/chest-goat-side.png', 1200)
white_cut(L + '14-Tile_YOTG_Dice.jpg', A + 'p/die.png', 900)
white_cut(L + '12-Tile_Yoga_d.jpg', A + 'p/wall-diag.png', 1800)
for i, f in enumerate(['07-Tile_YOTG_Drawer1.jpg', '06-Tile_YOTG_Drawer2.jpg', '05-Tile_YOTG_Drawer3.jpg', '04-Tile_YOTG_Drawer4.jpg']):
    white_cut(L + f, A + f'p/drawer-{i+1}.png', 1500)
# the chest handles are clear acrylic: the photo shows the white studio THROUGH them. On a coloured ground that reads as white paint, so the
# near-white pixels inside the two handle zones are made see-through (her reel note: "remove the white on the handles").
def clear_handles(p, zones):
    im = Image.open(p).convert('RGBA'); a = np.asarray(im).astype(int).copy(); h, w = a.shape[:2]
    rgb = a[..., :3]; nearw = (rgb.min(2) > 200) & ((rgb.max(2) - rgb.min(2)) < 28)
    zone = np.zeros((h, w), bool)
    for x0, y0, x1, y1 in zones: zone[int(h * y0):int(h * y1), int(w * x0):int(w * x1)] = True
    k = np.clip((rgb.min(2) - 200) / 46.0, 0, 1)                       # pure white (the studio seen through / beside the handle) goes fully clear
    a[..., 3] = np.where(nearw & zone, (a[..., 3] * (1 - k * k)).astype(int), a[..., 3]); Image.fromarray(a.astype('uint8')).save(p)
clear_handles(A + 'p/chest-open.png', [(0, .52, .10, .84), (.90, .52, 1, .84)])
for i in range(4): clear_handles(A + f'p/drawer-{i+1}.png', [(0, 0, .16, .13), (.80, 0, 1, .13)])

# ---------- 3. racks: the brands' own product photos ----------
def cover(im, w, h, cx=.5, cy=.5, zoom=1.0):
    s = max(w / im.width, h / im.height) * zoom; im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((im.width - w) * cx); y = round((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
RK = [('omm-pink-quartz.jpg', 'rack-omm-pink-quartz.jpg', .5, .52, 1.0), ('mfm-macaron-purple.png', 'rack-mfm-macaron-purple.jpg', .5, .5, 1.0), ('mm-cornflower.png', 'rack-mm-cornflower-blue.jpg', .45, .5, 1.0)]
for src, out, cx, cy, z in RK:
    im = Image.open(SRC_RACKS + src) if os.path.exists(SRC_RACKS + src) else None
    if im is None: assert os.path.exists(A + 'p/' + out), 'rack photo missing: ' + src; continue
    if im.mode == 'RGBA': bg = Image.new('RGB', im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[3]); im = bg
    cover(im.convert('RGB'), 900, 600, cx, cy, z).save(A + 'p/' + out, quality=93)

# ---------- 4. mats (full mats, her order) + match cards ----------
spec = json.load(open(R + f'scripts/albumcard/specs/{KEY}_dec09.json'))['mats']; man = json.load(open(R + f'assets/cards/{KEY}/manifest.json'))['cards']
assert [c['mat'] for c in man] == [m['name'] for m in spec], 'cards not in her order'
def trim_white(im):
    a = np.asarray(im.convert('RGB')).astype(int); nw = ~((a.min(2) > 238) & ((a.max(2) - a.min(2)) < 12)); ys, xs = np.where(nw)
    if not len(ys): return im
    rows = nw.mean(1) > .5; cols = nw.mean(0) > .5; ys = np.where(rows)[0]; xs = np.where(cols)[0]
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)) if len(ys) and len(xs) else im
D = []
for c, m in zip(man, spec):
    n = c['order']; im = Image.open(R + m['img']).convert('RGB')
    im = trim_white(im)   # the FULL mat, never the spec's zoom box (her note: Flor de Oro showed only a corner); s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width - s) // 2 + s, (im.height - s) // 2 + s))
    im.resize((560, 560), Image.LANCZOS).save(A + f'm/{n:02d}.jpg', quality=86)
    a = np.asarray(im.resize((48, 48))).reshape(-1, 3).astype(float); sat = a.max(1) - a.min(1); col = a[sat >= np.percentile(sat, 55)].mean(0)
    cp = CACHE + f'c/{n:02d}.jpg'
    if not os.path.exists(cp): Image.open(R + f'assets/cards/{KEY}/' + c['file']).convert('RGB').resize((864, 1080), Image.LANCZOS).save(cp, quality=90)
    D.append({'n': n, 'mat': c['mat'], 'brand': c['brand'], 'group': c['group'], 'retired': bool(c['retired_mat']), 'holiday': bool(c['holiday']), 'partner': bool(c['partner']),
              'img': f'm/{n:02d}.jpg', 'card': f'c/{n:02d}.jpg', 'col': '#%02x%02x%02x' % tuple(int(v) for v in col)})
# her Oh My Mahjong batch = everything before the first other-brand pick (Britt Mills Haven), in her order; LoveShackFancy Fleur sits in it (her order)
first_other = next(i for i, d in enumerate(D) if d['brand'] not in ('Oh My Mahjong', 'LoveShackFancy'))
OMM = [d['n'] for d in D[:first_other]]; HOL = [d['n'] for d in D if d['holiday']]; OTHER = [d['n'] for d in D if d['n'] not in OMM and not d['holiday']]
data = {'mats': D, 'omm': OMM, 'other': OTHER, 'holiday': HOL, 'counts': {'all': len(D), 'omm': len(OMM), 'other': len(OTHER), 'holiday': len(HOL), 'non_holiday': len(D) - len(HOL),
        'omm_current': sum(1 for d in D if d['n'] in OMM and not d['retired']), 'omm_retired': sum(1 for d in D if d['n'] in OMM and d['retired']), 'other_brands': len({d['brand'] for d in D if d['n'] in OTHER})}}

# ---------- 5. real Find Your Mat-ch (1.25.18, live): the Goat tiles on Oh My Mahjong mats, captured from the real app ----------
# shot i shows mat FYM[i] (the deck after i swipes, brand lock on). scripts/social/goat_r2/fym_capture.py makes the shots.
FYM = ['Year of the Goat', 'Lotus Cove', 'Heron', 'Chantilly', 'Luna', 'Eloise', 'Flor de Oro', 'Winterberry', 'Lily', 'Radiance', 'Plume and Bloom', 'Jade', 'Elysium']
got = []
for i, nm in enumerate(FYM):
    s = SRC_FYM + f's{i:02d}.png'; o = A + f'fym/screen-{i:02d}.jpg'
    if os.path.exists(s): Image.open(s).convert('RGB').save(o, quality=86)
    if os.path.exists(o): got.append({'i': i, 'mat': nm, 'img': f'fym/screen-{i:02d}.jpg'})
for a, b in (('mc-a.jpg', 'card-goat.jpg'), ('mc-d.jpg', 'card-chantilly.jpg'), ('mc-e.jpg', 'card-flor-de-oro.jpg'), ('mc-b.jpg', 'card-luna.jpg')):
    if os.path.exists(SRC_FYM + a): Image.open(SRC_FYM + a).convert('RGB').resize((810, 1440), Image.LANCZOS).save(A + 'fym/' + b, quality=88)
# the clean Table view (the Goat tiles + racks on the mat, as the app draws it on its match card), cut out of the app's own match cards
for a, b in (('mc-a.jpg', 'tv-goat.jpg'), ('mc-d.jpg', 'tv-chantilly.jpg'), ('mc-e.jpg', 'tv-flor-de-oro.jpg'), ('mc-b.jpg', 'tv-luna.jpg')):
    if os.path.exists(SRC_FYM + a):
        im = Image.open(SRC_FYM + a).convert('RGB'); k = im.width / 2160.0
        im.crop((round(276 * k), round(1046 * k), round(1884 * k), round(2654 * k))).resize((1200, 1200), Image.LANCZOS).save(A + 'fym/' + b, quality=90)
data['fym'] = got
json.dump(data, open(A + 'data.json', 'w'), indent=1)
print(json.dumps(data['counts']), len(got), 'fym screens')
