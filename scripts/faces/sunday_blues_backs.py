"""Many different tile backs from Sunday's real back photos, so no two backs in one picture carry the same reflection
(Tiffany Jan 2 2027 1:27am: "the same 3 or 4 lines on a tile. They need to look more random than that").
Each back = a random window (place, size, angle, mirror) of the two clean back photos (BK-b, BK-c; the lined one, BK-a, is not used for
the body), softened, at a random strength, inside the real tile outline. Usage: sunday_blues_backs.py <folder with BK-b.png BK-c.png> <n>"""
import sys, os, glob, random
import numpy as np
from PIL import Image, ImageFilter
S, N = sys.argv[1], int(sys.argv[2]); R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); C = R + '/assets/tiles/faces/sunday-blues/cut/'
b = Image.open(C + 'back.png').convert('RGBA'); A = np.asarray(b).astype(float); al = A[..., 3]; bb = b.getbbox(); w, h = bb[2] - bb[0], bb[3] - bb[1]; mean = A[..., :3][al > 250].mean(0)
pad = Image.new('L', (b.width + 200, b.height + 200)); pad.paste(b.getchannel('A'), (100, 100))
def ins(k, g): return np.asarray(pad.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.GaussianBlur(g)).crop((100, 100, 100 + b.width, 100 + b.height))).astype(float)[..., None] / 255
inner = ins(25, 7)
B = Image.open(S + '/BK-b.png').convert('RGB').crop((75, 90, 650, 620)); K = Image.open(S + '/BK-c.png').convert('RGB'); m = Image.new('L', K.size, 0); m.paste(255, (430, 280, 690, 640)); K = Image.composite(K.filter(ImageFilter.MedianFilter(61)).filter(ImageFilter.GaussianBlur(8)), K, m.filter(ImageFilter.GaussianBlur(25))).crop((270, 100, 640, 880))
def tile(im):   # mirrored all round, so any angle and place stays inside real back surface
    T = Image.new('RGB', (im.width * 3, im.height * 3))
    for i in range(3):
        for j in range(3): t = im.transpose(0) if i % 2 == 0 else im; T.paste(t.transpose(1) if j % 2 == 0 else t, (i * im.width, j * im.height))
    return T
src = [tile(x.filter(ImageFilter.GaussianBlur(5))) for x in (B, K)]; rnd = random.Random(20270102)
for f in glob.glob(C + 'back-*.png'): os.remove(f)
for n in range(1, N + 1):
    T = src[rnd.random() < .4]; T = T.rotate(rnd.uniform(0, 360), Image.BICUBIC, center=(T.width / 2, T.height / 2)); z = rnd.uniform(.55, 1.15); cw, ch = w * z * .62, h * z * .62
    cx, cy = T.width / 2 + rnd.uniform(-.16, .16) * T.width, T.height / 2 + rnd.uniform(-.16, .16) * T.height; p = T.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((w, h), 3)
    f = Image.new('RGB', b.size); f.paste(p, bb[:2]); X = np.asarray(f).astype(float); mu = X[al > 250].mean(0); Y = mean * rnd.uniform(.96, 1.05) + (X - mu) * rnd.uniform(.3, .62)
    edge = mean * rnd.uniform(1.02, 1.14); o = A.copy(); o[..., :3] = np.clip(edge * (1 - inner) + Y * inner, 0, 255); Image.fromarray(o.astype('uint8')).save(C + f'back-{n:02d}.png')
