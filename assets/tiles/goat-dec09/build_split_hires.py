#!/usr/bin/env python3
"""Year of the Goat faces|backs split at FULL source resolution (Dec 10 2026, creative review).
The approved split (build_split.py, her cover pick) was built from the 1946px copy of OMM's Tile_Yoga_a photo and saved 700px tall, so every
launch asset that enlarges it (cover, Her colors, Her faces, the Top 12 centre, the reel) was a soft upscale. Same composition, same crop,
same backs recipe, built from OMM's 3948px original (assets/launches/.../08-Tile_Yoga_a.jpg): 1854px tall, 2.6x the pixels per tile.
Also writes the match-card circle at 1600px. The 700px files are untouched (match cards and Find Your Mat-ch still read them).
Usage: python3 assets/tiles/goat-dec09/build_split_hires.py   -> ...-split-5x5@2x.jpg, ...-circle@2x.jpg, ...-faces-5x5@2x.jpg, ...-backs-5x5@2x.jpg"""
import os, random
import cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.dirname(os.path.dirname(os.path.dirname(D[:-1]))) + '/'
random.seed(7)
src = cv2.imread(R + 'assets/launches/oh-my-mahjong-year-of-the-goat-collection/08-Tile_Yoga_a.jpg'); K = src.shape[0] / 1946.0
s = lambda v: v * K
TL, TR, BR, BL = np.float32([[1626.0, 1476.7], [1728.2, 1572.1], [1601.6, 1707.8], [1499.4, 1612.4]]) * K
W, H = round(s(140)), round(s(186))
M = cv2.getPerspectiveTransform(np.float32([TL, TR, BR, BL]), np.float32([[0, 0], [W, 0], [W, H], [0, H]]))
wood = cv2.warpPerspective(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
fx0, fy0, fw, fh = round(s(276)), round(s(556)), round(s(692)), round(s(914))
faces = src[fy0:fy0 + fh, fx0:fx0 + fw]
bg = np.array([150, 158, 165], np.float32)
canvas = np.zeros((fh, fw, 3), np.float32) + bg; shadow = np.zeros((fh, fw), np.float32)
tw, th = round(s(136)), round(s(181)); px, py = s(138), s(183)
inner = wood[round(s(14)):H - round(s(14)), round(s(12)):W - round(s(12))]
tile = cv2.resize(inner, (tw, th), interpolation=cv2.INTER_CUBIC).astype(np.float32)
yy0, xx0 = np.mgrid[0:th, 0:tw].astype(np.float32); rr = s(9.0)
cx = np.clip(xx0, rr, tw - 1 - rr); cy = np.clip(yy0, rr, th - 1 - rr); ta = np.clip(rr + 0.5 - np.hypot(xx0 - cx, yy0 - cy), 0, 1)
bl = cv2.GaussianBlur(tile, (0, 0), 1.6); tile = np.clip(tile * 1.35 - bl * 0.35, 0, 255)   # lighter sharpen than the 700px build: the grain is real here
d = np.minimum(np.minimum(xx0, tw - 1 - xx0), np.minimum(yy0, th - 1 - yy0))
SH = 0.82 + 0.18 * np.clip(d / s(7.0), 0, 1); HL = np.clip(1 - yy0 / s(5.0), 0, 1) * np.clip(d / s(2.0), 0, 1) * 14
places = [(int(c * px + s(2)), int(r * py + s(2))) for r in range(5) for c in range(5)]
def paste(img, alpha, x, y, dst, dsta=None):
    h, w = alpha.shape; x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, fw), min(y + h, fh)
    if x1 <= x0 or y1 <= y0: return
    sub = alpha[y0 - y:y1 - y, x0 - x:x1 - x]
    if dsta is not None: dsta[y0:y1, x0:x1] = np.maximum(dsta[y0:y1, x0:x1], sub); return
    dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - sub[..., None]) + img[y0 - y:y1 - y, x0 - x:x1 - x] * sub[..., None]
for x, y in places: paste(None, ta, x + round(s(3)), y + round(s(5)), None, shadow)
canvas *= (1 - (cv2.GaussianBlur(shadow, (0, 0), s(2)) * 0.35)[..., None])
for x, y in places:
    v = random.choice([0, 1, 2, 3]); t = tile.copy()
    if v & 1: t = t[:, ::-1]
    if v & 2: t = t[::-1]
    t = np.clip(t * random.uniform(0.97, 1.03), 0, 255); t = np.clip(t * SH[..., None] + HL[..., None], 0, 255)
    paste(t, ta, x, y, canvas)
backs = canvas.astype(np.uint8)
out = np.hstack([faces, np.full((fh, round(s(10)), 3), 255, np.uint8), backs])
N = 'oh-my-mahjong-year-of-the-goat-'
cv2.imwrite(D + N + 'split-5x5@2x.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 92])
cv2.imwrite(D + N + 'faces-5x5@2x.jpg', faces, [cv2.IMWRITE_JPEG_QUALITY, 92]); cv2.imwrite(D + N + 'backs-5x5@2x.jpg', backs, [cv2.IMWRITE_JPEG_QUALITY, 92])
# the circle (circle.py), same picks, at source resolution
cw, ch, ox, oy = round(s(132)), round(s(178)), s(278), s(558)
cell = lambda c, r: src[round(oy + r * py):round(oy + r * py) + ch, round(ox + c * px):round(ox + c * px) + cw]
picks = [(0,0),(1,0),(6,0),(8,0),(0,1),(3,1),(9,1),(2,0),(0,2),(4,2),(9,2),(5,4),(0,3),(2,3),(5,3),(4,3),(0,4),(1,4),(2,4),(3,4)]
PX, PY = round(px), round(py); fx = np.full((5 * PY, 4 * PX, 3), (196, 200, 204), np.uint8)
for i, (c, r) in enumerate(picks):
    x = (i % 4) * PX + round(s(3)); y = (i // 4) * PY + round(s(2)); fx[y:y + ch, x:x + cw] = cell(c, r)
wd = backs[0:5 * PY, 0:5 * PY - 4 * PX - round(s(8))]; wd = cv2.copyMakeBorder(wd, 0, fx.shape[0] - wd.shape[0], 0, 0, cv2.BORDER_REPLICATE)
sq = np.hstack([fx, np.full((fx.shape[0], round(s(8)), 3), 255, np.uint8), wd]); S = max(sq.shape[:2])
pad = np.full((S, S, 3), (196, 200, 204), np.uint8); pad[(S - sq.shape[0]) // 2:(S - sq.shape[0]) // 2 + sq.shape[0], (S - sq.shape[1]) // 2:(S - sq.shape[1]) // 2 + sq.shape[1]] = sq
cv2.imwrite(D + N + 'circle@2x.jpg', cv2.resize(pad, (1600, 1600), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 93])
print(out.shape, 'split;', K)
