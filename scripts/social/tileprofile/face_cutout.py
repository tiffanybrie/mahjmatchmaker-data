"""Clean tile-face cutouts for profile slides (Tiffany Dec 6 7:02pm: "The tile shots also are not cut out well"). A face crop often carries a
dark sliver of the next tile or the background on its edges. This keeps only the tile itself: the biggest light region (the face is
ivory/white), cropped to it, a rounded-corner alpha mask 3px inside the edge. Writes <face>.png as RGBA next to a kept <face>.orig.png.
cut_ok() is the gate: no dark pixel may touch the visible edge ring. Usage: python3 face_cutout.py <faces dir> [face keys...]"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
def cut(src):
    im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(int)
    light = (a.min(2) > 150) & ((a.max(2) - a.min(2)) < 60)          # ivory / white tile body (faces' art is inside it)
    light = ndimage.binary_closing(light, iterations=4); light = ndimage.binary_fill_holes(light)
    lab, n = ndimage.label(light)
    if not n: return im.convert('RGBA')
    big = 1 + int(np.argmax(ndimage.sum(light, lab, range(1, n + 1)))); m = lab == big
    ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    # rows/cols that are mostly tile: trims a partly-dark edge band
    rows = m[:, x0:x1].mean(1); cols = m[y0:y1, :].mean(0)
    while y0 < y1 and rows[y0] < .85: y0 += 1
    while y1 > y0 and rows[y1 - 1] < .85: y1 -= 1
    while x0 < x1 and cols[x0] < .85: x0 += 1
    while x1 > x0 and cols[x1 - 1] < .85: x1 -= 1
    c = im.crop((x0 + 2, y0 + 2, x1 - 2, y1 - 2)); W, H = c.size; S = 4
    mk = Image.new('L', (W * S, H * S), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, W * S - 1, H * S - 1), int(min(W, H) * .11 * S), fill=255)
    mk = mk.resize((W, H), Image.LANCZOS); c = c.convert('RGBA'); c.putalpha(mk); return c
def cut_ok(png):
    a = np.asarray(Image.open(png).convert('RGBA')).astype(int); al = a[..., 3] > 200
    ring = al & ~ndimage.binary_erosion(al, iterations=3)
    dark = a[..., :3].min(2) < 110
    return float((dark & ring).sum()) / max(1, ring.sum()) < 0.01
if __name__ == '__main__':
    d = sys.argv[1].rstrip('/') + '/'; keys = sys.argv[2:] or [f[:-4] for f in os.listdir(d) if f.endswith('.png') and not f.endswith('.orig.png')]
    bad = []
    for k in keys:
        src = d + k + '.orig.png'
        if not os.path.exists(src): os.rename(d + k + '.png', src)
        cut(src).save(d + k + '.png')
        if not cut_ok(d + k + '.png'): bad.append(k)
    print('cut', len(keys), 'faces; edge check failed:', bad); sys.exit(1 if bad else 0)
