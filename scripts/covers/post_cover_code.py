#!/usr/bin/env python3
"""THE 4:5 GRID COVER WITH THE CODE (same approved look as reel_cover_code.py, Tiffany Dec 30 2026: option A white pill, "MATCH ALBUM"
under our name) for the October album-cover IMAGE posts. Source = assets/covers/albums/uniform-v3/<slug>.jpg (the files she posted Oct 20).
Usage: post_cover_code.py <outdir> <slug> [...]   Brand is read from registers/current-assets.json, never typed.
Only two places change: the FIND YOUR MATCH words -> MATCH ALBUM, and the white pill under the panel. Any failed self-check = no file."""
import sys, os, re, json, difflib, io, subprocess, colorsys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import code_line as CL, reel_cover_code as RC
W, H = 1080, 1350; BOX = (127, 1119, 953, 1289)
TXT = np.array([251, 246, 238.])
def inkmap(a):
    """0 = panel, 1 = our cream lettering, measured along the line between the panel's own colour and cream (works on light and bright panels)"""
    q = a[CL.Y0:CL.Y1, CL.X0:CL.X1].astype(float); bg = np.median(q.reshape(-1, 3), 0); u = TXT - bg
    return ((q - bg) @ u) / (u @ u)
def tagline(a):
    """take out the old words AND their soft shadow, draw MATCH ALBUM"""
    t = inkmap(a); m = np.zeros(a.shape[:2], np.uint8); m[CL.Y0:CL.Y1, CL.X0:CL.X1] = cv2.dilate((t > .22).astype(np.uint8) * 255, np.ones((13, 13), np.uint8))
    im = Image.fromarray(cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)); d = ImageDraw.Draw(im); f = ImageFont.truetype(CL.FONT, 30); bb = f.getbbox('M')
    RC.center(d, 'MATCH ALBUM', f, (CL.Y0 + CL.Y1) / 2 - (bb[1] + bb[3]) / 2, tuple(int(x) for x in TXT), 7); return im
def build(slug):
    e = RC.REG.get(slug)
    if not e or not e.get('brand'): return None, [f'{slug}: no brand in the register']
    if e.get('code_applies') is False: return None, [f'{slug}: this set takes no codes']
    if 'tigre' in e['brand'].lower(): return None, [f'{slug}: Tigre de Tartan is never shown next to a code']
    p = RC.R + f'assets/covers/albums/uniform-v3/{slug}.jpg'
    if not os.path.exists(p): return None, [f'{slug}: no 4:5 cover']
    src = Image.open(p).convert('RGB'); a = np.asarray(src).copy(); im = tagline(a)
    pc = np.median(np.concatenate([a[300:360, 380:700].reshape(-1, 3), a[830:900, 200:880].reshape(-1, 3)]), 0)
    h, sat, v = colorsys.rgb_to_hsv(*[float(x) / 255 for x in pc]); sat = min(1, sat * 1.7) if sat > .06 else sat
    lum = lambda c: .299 * c[0] + .587 * c[1] + .114 * c[2]; ink = [x * 255 for x in colorsys.hsv_to_rgb(h, sat, v)]
    while lum(ink) > 112: v *= .97; ink = [x * 255 for x in colorsys.hsv_to_rgb(h, sat, v)]      # same colour as the panel, deep enough to read on white
    ink = [int(x) for x in ink]
    ink = tuple(ink); s = Image.new('L', im.size, 0)
    ImageDraw.Draw(s).rounded_rectangle((BOX[0], BOX[1] + 10, BOX[2], BOX[3] + 10), 85, fill=110)
    im.paste((20, 25, 45), (0, 0), s.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(im); d.rounded_rectangle(BOX, 85, fill=(255, 255, 255))
    t = f"{e['brand'].upper()} DISCOUNT CODE"
    RC.center(d, t, RC.fit(t, RC.POP, 30, 5, BOX[2] - BOX[0] - 110), BOX[1] + 20, ink, 5); RC.center(d, 'MAHJMATCH', ImageFont.truetype(RC.CAP, 84), BOX[1] + 58, ink, 3)
    return (src, im, e['brand']), []
def check(src, out, brand):
    P = []; df = np.abs(np.asarray(out).astype(int) - np.asarray(src).astype(int)).max(2)
    df[CL.Y0:CL.Y1, CL.X0:CL.X1] = 0; df[BOX[1] - 40:BOX[3] + 61, BOX[0] - 60:BOX[2] + 60] = 0
    n = int((df > 24).sum())
    if n > 40: P.append(f'{n} pixels changed outside the two edit places')
    def read(b, neg=False):
        c = out.crop(b).convert('L'); c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS)
        c = c.point(lambda v: 0 if v < 170 else 255); buf = io.BytesIO(); c.save(buf, 'PNG')
        return re.sub(r'[^A-Z0-9]', '', subprocess.run(['tesseract', '-', '-', '--psm', '7'], input=buf.getvalue(), capture_output=True).stdout.decode(errors='ignore').upper())
    sim = lambda x, y: difflib.SequenceMatcher(None, x, y).ratio(); key = lambda b: re.sub(r'[^A-Z0-9]', '', b.upper()) + 'DISCOUNTCODE'
    t = inkmap(np.asarray(out)); tm = Image.fromarray((255 - np.clip(t, 0, 1) * 255).astype(np.uint8)); tm = tm.resize((tm.width * 3, tm.height * 3), Image.LANCZOS)
    pad = Image.new('L', (tm.width + 80, tm.height + 80), 255); pad.paste(tm, (40, 40)); buf = io.BytesIO(); pad.point(lambda v: 0 if v < 128 else 255).save(buf, 'PNG')
    tl = re.sub(r'[^A-Z]', '', subprocess.run(['tesseract', '-', '-', '--psm', '7'], input=buf.getvalue(), capture_output=True).stdout.decode(errors='ignore').upper())
    if sim(tl, 'MATCHALBUM') < .85: P.append(f'the line under our name does not read MATCH ALBUM ({tl!r}): old words may show through')
    big = read((BOX[0] + 50, BOX[1] + 56, BOX[2] - 50, BOX[1] + 160)); top = read((BOX[0] + 50, BOX[1] + 12, BOX[2] - 50, BOX[1] + 60))
    if sim(big, 'MAHJMATCH') < .88: P.append(f'pill does not read MAHJMATCH ({big!r})')
    if sim(top, key(brand)) < .88: P.append(f'pill does not read the brand ({top!r})')
    for o in RC.BRANDS:
        if o != brand and sim(top, key(o)) >= sim(top, key(brand)): P.append(f'pill reads closer to {o}')
    return P
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); bad = 0
    for slug in sys.argv[2:]:
        r, P = build(slug)
        if r:
            src, im, brand = r; fp = f"{out}/{slug}-cover-with-code.jpg"; im.save(fp, quality=95, subsampling=0); P = check(src, Image.open(fp).convert('RGB'), brand)
            if P: os.remove(fp)
        bad += bool(P); print(('REFUSED ' if P else 'OK      ') + slug + ' | ' + str((RC.REG.get(slug) or {}).get('brand')) + ' ' + '; '.join(P))
    sys.exit(bool(bad))
