#!/usr/bin/env python3
"""FIRST YEAR IN MATCHES reel (Tiffany Dec 30 2026 7:12pm: Find Your Mat-ch leads, upbeat like the pinned launch reel, new branding).
Parts, each rendered at 1080x1920 (docs/social/REEL-ARSENAL.md G): T title, C2n album counter (C2 in the new look), P punch text,
B2w Sadie Jane v7 table-view footage (B2) on a white ground, S stat punches, K code + partner logos, Z sign-off.
Usage: build.py <workdir>  (needs <workdir>/src/sj.mp4 and fret.png). Writes <workdir>/first-year-in-matches.mp4 + cover."""
import os, sys, glob, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/mahjmatchmaker-data/'; W = sys.argv[1]; FR = W + '/frames'; os.makedirs(FR, exist_ok=True)
CAP = R + 'assets/fonts/CaprasimoMM.ttf'; POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'; POPB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
ITA = R + 'assets/fonts/PlayfairDisplay-BoldItalic.ttf'
NAVY, INK, ROSE, WHITE = (29, 69, 132), (31, 58, 107), (214, 96, 140), (255, 255, 255)
WHEEL = [(229,83,75),(242,138,106),(245,160,61),(244,205,75),(185,207,92),(87,176,111),(47,176,162),(95,180,230),(47,111,196),(127,107,203),(198,124,196),(245,108,140)]
FPS = 30; N = [0]
_f = Image.open(W + '/src/fret.png').convert('RGBA'); FRET = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); _c = 520; _s = 260
for (sx, sy), (dx, dy) in (((0, 0), (36, 360)), ((_f.width - _c, 0), (1080 - 36 - _s, 360)), ((0, _f.height - _c), (36, 1600 - _s)), ((_f.width - _c, _f.height - _c), (1080 - 36 - _s, 1600 - _s))):
    FRET.alpha_composite(_f.crop((sx, sy, sx + _c, sy + _c)).resize((_s, _s), Image.LANCZOS), (dx, dy))   # the four corner pieces at half size, inside the safe area
FLAME = Image.open(R + 'assets/brand/flame-heart.png').convert('RGBA'); WORD = Image.open(R + 'assets/brand/mahjmatchmaker-wordmark-notag.png').convert('RGBA')
def F(p, s): return ImageFont.truetype(p, s)
def base(fret=True):
    im = Image.new('RGB', (1080, 1920), WHITE)
    if fret: im.paste(FRET, (0, 0), FRET)
    return im
def ctext(d, t, f, y, fill, tr=0, cx=540):
    w = sum(f.getlength(c) for c in t) + tr * (len(t) - 1); x = cx - w / 2
    for c in t: d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + tr
def emit(im, n=1):
    for _ in range(n): im.save(f'{FR}/{N[0]:05d}.jpg', quality=93, subsampling=0); N[0] += 1
def punch(im, frames, pop=5):
    """hold a card; first `pop` frames scale in from 1.05 (white ground, so no edge shows)"""
    for i in range(frames):
        if i < pop:
            s = 1.05 - 0.05 * (i + 1) / pop; w, h = int(1080 * s), int(1920 * s); z = im.resize((w, h), Image.BICUBIC)
            fr = z.crop(((w - 1080) // 2, (h - 1920) // 2, (w - 1080) // 2 + 1080, (h - 1920) // 2 + 1920))
        else: fr = im
        emit(fr)
def lines(rows, top=None, fret=True, mark=False):
    """rows = [(text, size, colour, font)] centred as a block in the safe area"""
    im = base(fret); d = ImageDraw.Draw(im); fs = [F(r[3] if len(r) > 3 else CAP, r[1]) for r in rows]
    hs = [int(r[1] * 1.16) for r in rows]; H = sum(hs) + (150 if mark else 0); y = top if top is not None else (360 + 1600) // 2 - H // 2
    if mark:
        fl = FLAME.resize((120, 130), Image.LANCZOS); im.paste(fl, (480, y), fl); y += 150
    for r, f, h in zip(rows, fs, hs): ctext(d, r[0], f, y, r[2]); y += h
    return im
def pill(d, box, fill, r=None): d.rounded_rectangle(box, r or (box[3] - box[1]) // 2, fill=fill)
# ---------- T title
T = lines([('Our first year', 112, NAVY), ('in matches.', 112, ROSE)], mark=True); punch(T, 60)
# ---------- P punch: then came Find Your Mat-ch
im = lines([('We built', 84, NAVY)], top=640); d = ImageDraw.Draw(im)
f1, f2 = F(CAP, 120), F(ITA, 124); parts = [('Find ', f1, NAVY), ('Your ', f2, ROSE), ('Mat-ch', f1, NAVY)]; w = sum(f.getlength(t) for t, f, _ in parts); x = 540 - w / 2
for t, f, c in parts: d.text((x, 790 if f is f1 else 782), t, font=f, fill=c); x += f.getlength(t)
punch(im, 38)
# ---------- B2w app footage on white
def clip(t0, dur, top):
    tmp = W + '/tmp_clip'; os.makedirs(tmp, exist_ok=True)
    for f in glob.glob(tmp + '/*.png'): os.remove(f)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-i', W + '/src/sj.mp4', '-t', str(dur), '-vf', 'fps=30', tmp + '/%04d.png'], check=True)
    bg = np.array([249, 238, 233], float); ring = Image.new('L', (1080, 1920), 255); ImageDraw.Draw(ring).rounded_rectangle((42, top + 10, 1038, 2200), 100, fill=0); ring = np.asarray(ring) > 0
    for f in sorted(glob.glob(tmp + '/*.png')):
        a = np.asarray(Image.open(f).convert('RGB')).astype(float); k = a / bg; km = k.mean(2); ok = ring & (np.abs(k - km[..., None]).max(2) < 0.035) & (km > 0.55) & (km <= 1.03)
        g = np.clip(km * 255, 0, 255); a[ok] = np.repeat(g[ok][:, None], 3, 1); o = np.full_like(a, 255.0); o[150:] = a[:-150]; emit(Image.fromarray(o.astype(np.uint8)))   # moved down 150 px (not resized) so the headline clears the account name
clip(14.6, 3.0, 360); clip(18.0, 4.4, 360); clip(23.0, 3.4, 360)   # windows with no retired / sold-out mat on screen
# ---------- S stat punches
for big, small, col in (('2,700+', 'mats', WHEEL[8]), ('470', 'tile sets', WHEEL[5]), ('New', 'collections for the sets you own', WHEEL[2])):
    im = base(); d = ImageDraw.Draw(im); ctext(d, big, F(CAP, 250), 600, col); f = F(CAP, 96 if len(small) < 12 else 62); ctext(d, small, f, 900, NAVY); punch(im, 36, 4)
# ---------- C2n album counter
covers = sorted(glob.glob(R + 'assets/covers/albums/uniform-v3/*.jpg')); TOTAL = 51
pick = [covers[i] for i in (0, 7, 14, 21, 28, 35, 42, 48)]
for k, c in enumerate(pick):
    im = base(False); cv = Image.open(c).convert('RGB').resize((800, 1000), Image.LANCZOS)
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((140, 510, 940, 1510), 36, fill=120); im.paste((60, 70, 100), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
    m = Image.new('L', (800, 1000), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 800, 1000), 36, fill=255); im.paste(cv, (140, 490), m); d = ImageDraw.Draw(im)
    n = round(TOTAL * (k + 1) / len(pick)); t = f'{n} MATCH ALBUMS'; f = F(POPB, 46); w = f.getlength(t) + 8 * (len(t) - 1)
    pill(d, (540 - w / 2 - 44, 350, 540 + w / 2 + 44, 442), NAVY); ctext(d, t, f, 362, WHITE, 8); emit(im, 7)
wall = Image.new('RGB', (1080, 1920), WHITE); tw, th = 216, 270
for i in range(8 * 5):
    cv = Image.open(covers[i % len(covers)]).convert('RGB').resize((tw, th), Image.LANCZOS); wall.paste(cv, ((i % 5) * tw, (i // 5) * th - 120))
card = wall.copy(); d = ImageDraw.Draw(card)
sh = Image.new('L', card.size, 0); ImageDraw.Draw(sh).rounded_rectangle((150, 640, 930, 1180), 48, fill=150); card.paste((20, 30, 60), (0, 0), sh.filter(ImageFilter.GaussianBlur(26))); d = ImageDraw.Draw(card)
d.rounded_rectangle((150, 620, 930, 1160), 48, fill=WHITE); ctext(d, str(TOTAL), F(CAP, 230), 640, NAVY); ctext(d, 'match albums', F(CAP, 84), 900, NAVY); ctext(d, 'and counting...', F(ITA, 58), 1020, ROSE)
emit(wall, 6); punch(card, 54, 4)
cv = wall.copy(); sh = Image.new('L', cv.size, 0); ImageDraw.Draw(sh).rounded_rectangle((70, 620, 1010, 1320), 48, fill=150); cv.paste((20, 30, 60), (0, 0), sh.filter(ImageFilter.GaussianBlur(26))); dc = ImageDraw.Draw(cv); dc.rounded_rectangle((70, 600, 1010, 1300), 48, fill=WHITE)
ctext(dc, 'Our first year', F(CAP, 104), 660, NAVY); ctext(dc, 'in matches.', F(CAP, 104), 782, ROSE); pill(dc, (120, 960, 960, 1130), NAVY); ctext(dc, 'CODE: MAHJMATCH', F(CAP, 72), 1000, WHITE, 3); ctext(dc, '49 partner brands', F(ITA, 50), 1175, ROSE); os.makedirs(W + '/send', exist_ok=True); cv.save(W + '/send/first-year-in-matches-reel-cover.jpg', quality=95)   # the cover: the album wall, title, code
# ---------- K one code + partner logos
logos = sorted(glob.glob(R + 'assets/hub/build-2026-11-07/trim/*.png'))
im = base(False); d = ImageDraw.Draw(im); ctext(d, '49 partner brands.', F(CAP, 88), 345, NAVY); ctext(d, 'One code.', F(CAP, 88), 451, ROSE)
pill(d, (90, 590, 990, 780), NAVY); ctext(d, 'MAHJMATCH', F(CAP, 104), 622, WHITE, 4)
cw, ch, gap = 190, 100, 16; per = 5; x0 = (1080 - (per * cw + (per - 1) * gap)) // 2
for i, lf in enumerate(logos[:30]):
    x = x0 + (i % per) * (cw + gap); y = 850 + (i // per) * (ch + gap); d.rounded_rectangle((x, y, x + cw, y + ch), 22, fill=WHITE, outline=(225, 229, 238), width=2)
    lg = Image.open(lf).convert('RGBA'); lg.thumbnail((cw - 26, ch - 26), Image.LANCZOS); im.paste(lg, (x + (cw - lg.width) // 2, y + (ch - lg.height) // 2), lg)
K = im; punch(K, 84, 5)
# ---------- Z sign-off
im = base(); fl = FLAME.resize((150, 163), Image.LANCZOS); im.paste(fl, (465, 430), fl); wd = WORD.resize((700, 95), Image.LANCZOS); im.paste(wd, (190, 630), wd); d = ImageDraw.Draw(im)
ctext(d, "Here's to year two.", F(CAP, 92), 800, NAVY); ctext(d, 'Free at mahjmatchmaker.com', F(ITA, 50), 930, ROSE)
pill(d, (110, 1060, 970, 1220), NAVY); ctext(d, 'CODE MAHJMATCH', F(CAP, 66), 1102, WHITE, 3); punch(im, 108, 5)
print('frames', N[0], 'seconds', round(N[0] / FPS, 2))
if '--cover-only' in sys.argv: sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', FR + '/%05d.jpg', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', '-preset', 'slow', '-movflags', '+faststart', W + '/first-year-in-matches.mp4'], check=True)
