"""Story size (1080x1920) from the 4:5 profile slides: the card sits inside Instagram's safe zone on a wall of the set's own tile backs.
Usage: story_from_slides.py <slides dir> <tile back png> <outdir> <n,n,...>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
src, back, out, names = sys.argv[1:5]; os.makedirs(out, exist_ok=True); W, H = 1080, 1920
b = Image.open(back).convert('RGBA'); tw = 196; b = b.resize((tw, round(b.height * tw / b.width)), 3); bb = b.getbbox(); b = b.crop(bb); gx, gy = b.width + 10, b.height + 10
bg = Image.new('RGB', (W, H), '#dfe6ee'); x0 = (W - 6 * gx + 10) // 2
for r in range(H // gy + 2):
    for c in range(6): bg.paste(b, (x0 + c * gx, r * gy - 60), b)
CW, CH, X, Y = 1000, 1266, 40, 262      # the card's own box inside a 1080x1350 slide is x 40, y 42
m = Image.new('L', (CW * 4, CH * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, CW * 4 - 1, CH * 4 - 1), 58 * 4, fill=255); m = m.resize((CW, CH), 3)
sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((X, Y + 14, X + CW, Y + CH + 14), 58, fill=150); sh = sh.filter(ImageFilter.GaussianBlur(22))
base = Image.composite(Image.new('RGB', (W, H), '#0c1626'), bg, sh)
for n in names.split(','):
    s = Image.open(f'{src}/{n}.png').convert('RGB').resize((1080, 1350), 3).crop((40, 42, 40 + CW, 42 + CH)); im = base.copy(); im.paste(s, (X, Y), m); im.save(f'{out}/{n}.jpg', quality=94)
