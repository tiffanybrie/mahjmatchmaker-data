#!/usr/bin/env python3
"""Album cover: swap ONLY the tagline words under our name for the code line (Tiffany Dec 30 2026 3:28-3:33pm).
"In your render you lost one of the lines. They're all double lines on those corners ... every time you've redone these
cover cards, you've jacked something up. Put your own checker on it."
So this touches nothing but the old letters: it inpaints the old tagline's own letter pixels inside the opening between the
frame's bottom lines (x 356-724, y 992-1034) and draws the new words there. The wordmark, frame and photo are not redrawn.
Then it CHECKS ITSELF: every pixel outside that box must equal the original (JPEG noise aside) or it writes nothing.
Usage: code_line.py <cover.jpg> <out.jpg> ["CODE: MAHJMATCH"]      exit 1 = refused, nothing written"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'; X0, X1, Y0, Y1 = 356, 724, 992, 1034
def build(src, txt):
    o = Image.open(src).convert('RGB')
    if o.size != (1080, 1350): raise SystemExit(f'REFUSED {src}: {o.size}, covers are 1080x1350')
    a = np.asarray(o).copy(); box = a[Y0:Y1, X0:X1].astype(int)
    bg = np.median(box.reshape(-1, 3), 0); m = np.zeros(a.shape[:2], np.uint8)
    m[Y0:Y1, X0:X1] = ((np.abs(box - bg).max(2) > 38) & (box.min(2) > bg.max() + 30)).astype(np.uint8) * 255
    m[Y0:Y1, X0:X1] = cv2.dilate(m[Y0:Y1, X0:X1], np.ones((5, 5), np.uint8))
    a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA); im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for size in range(30, 14, -1):
        f = ImageFont.truetype(FONT, size); tr = size * .22; w = sum(f.getlength(c) for c in txt) + tr * (len(txt) - 1)
        if w <= X1 - X0 - 16: break
    x = (1080 - w) / 2; asc = f.getbbox('M'); y = (Y0 + Y1) / 2 - (asc[1] + asc[3]) / 2
    for c in txt: d.text((x, y), c, font=f, fill=(251, 246, 238)); x += f.getlength(c) + tr
    return o, im
def check(o, n):
    """Only the box may differ. Returns list of problems."""
    a = np.asarray(o).astype(int); b = np.asarray(n).astype(int); diff = np.abs(a - b).max(2); diff[Y0:Y1, X0:X1] = 0
    bad = int((diff > 24).sum()); P = []
    if bad > 40: 
        ys, xs = np.where(diff > 24); P.append(f'{bad} pixels changed OUTSIDE the tagline box (x {xs.min()}-{xs.max()}, y {ys.min()}-{ys.max()}): frame lines, wordmark or photo were touched')
    nb = b[Y0:Y1, X0:X1]; bg = np.median(nb.reshape(-1, 3), 0); ink = (np.abs(nb - bg).max(2) > 60)
    if ink.sum() < 400: P.append('the new words did not draw')
    if ink[:, :4].any() or ink[:, -4:].any(): P.append('the new words touch the frame lines')
    return P
if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]; txt = sys.argv[3] if len(sys.argv) > 3 else 'CODE: MAHJMATCH'
    o, n = build(src, txt); n.save(dst, quality=96, subsampling=0); P = check(o, Image.open(dst).convert('RGB'))
    if P:
        import os; os.remove(dst); print(f'REFUSED {src}: ' + '; '.join(P)); sys.exit(1)
    print(f'OK {dst}: only the tagline words changed')
