#!/usr/bin/env python3
"""12 Days Days 7-12 album reels (Dec 13 2026): the album's REAL match cards, no Nov reel to rebuild from.
Timeline, one encode (encode_hq): tall cover card push-in -> A1 album flip (cards turning like pages, "Match 01 of NN",
Rackin' Rudolph template look) or A3 card wall (2 columns of cards filling the frame, drifting) -> the old reel's
Find Your Mat-ch section (kept, fitted above the link bar) -> holiday end card (holiday_endcard.py, fitted like album_template_reel).
Link bar (x 240-840, y 1620-1740) stays clear in every built frame; text starts at y >= 170.

Usage: album_flip_reel.py <spec.json> <out.mp4>
spec: {"mode": "flip"|"wall", "title": "Tinselle Emerald", "count": 24, "cover": tall.jpg, "cards": [{"img": path, "n": 1, "mat": "Polo Club"}],
       "fym": {"mp4": old.mp4, "ref_t": 17.0, "search": [12, 23]}, "endcard": end.mp4}"""
import json, sys, math, subprocess, pathlib, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from encode_hq import Encoder
R = pathlib.Path(__file__).resolve().parents[3]
W, H, FPS = 1080, 1920, 30
BG_TOP, BG_BOT = (222, 235, 250), (237, 242, 250)
PANEL = (248, 242, 233); GREEN = (31, 84, 56); RED = (168, 32, 42)
F = lambda n, s: ImageFont.truetype(str(R / 'assets/fonts' / n), s)
CAP = lambda s: F('Caprasimo.ttf', s)
ITAL = lambda s: F('playfair-display-latin-700-italic.woff2', s)
spec, out = json.load(open(sys.argv[1])), sys.argv[2]


def load_img(p):  # "git:<sha>:<path>" = the exact card the live album page pins
    if p.startswith('git:'):
        import io; _, sha, path = p.split(':', 2)
        return Image.open(io.BytesIO(subprocess.run(['git', '-C', str(R), 'show', f'{sha}:{path}'], capture_output=True, check=True).stdout))
    return Image.open(R / p)
rnd = random.Random(7)
SNOW = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(4, 14), rnd.uniform(8, 26)) for _ in range(40)]


def background(t):
    g = np.linspace(0, 1, H)[:, None]
    a = (np.array(BG_TOP) * (1 - g) + np.array(BG_BOT) * g)[:, None, :].repeat(W, 1)
    im = Image.fromarray(a.astype('uint8')); d = ImageDraw.Draw(im)
    for x, y, r, v in SNOW:
        yy = (y + v * t) % H
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(250, 252, 255), outline=(205, 220, 238), width=2)
    return im


def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)


def push(im, t):  # cover hold: slow push-in 1.00 -> 1.04, centred
    s = 1 + 0.04 * t; w, h = round(W * s), round(H * s)
    return im.resize((w, h), Image.LANCZOS).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))


def text_c(d, y, s, font, fill):
    w = d.textlength(s, font=font)
    while w > 900 and font.size > 30: font = font.font_variant(size=font.size - 2); w = d.textlength(s, font=font)
    l, _, r, _ = d.textbbox((0, y), s, font=font)   # centre the ink, not the advance width (Caprasimo bearings put it ~11px left)
    d.text(((W - (r - l)) / 2 - l, y), s, font=font, fill=fill)


# ---------- A1 flip: panel x60-1020, y190-1560; card 880x1100 at (100, 300); title y 212; caption y 1428
PX0, PY0, PX1, PY1 = 60, 190, 1020, 1560; CX, CY, CW, CH = 100, 300, 880, 1100


def panel_layer():
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((PX0 + 6, PY0 + 18, PX1 + 6, PY1 + 22), 44, fill=90)
    return sh.filter(ImageFilter.GaussianBlur(22))


SHADOW = None


def flip_page(base, card, n, count, mat, x0=0):
    global SHADOW
    if SHADOW is None: SHADOW = panel_layer()
    im = base.copy(); im.paste((150, 165, 185), (0, 0), SHADOW)
    # the pages under it (left edge of a stack, like the template)
    ImageDraw.Draw(im).rounded_rectangle((PX0 - 14, PY0 + 14, PX1 - 30, PY1 - 14), 44, fill=(236, 226, 210))
    d = ImageDraw.Draw(im); d.rounded_rectangle((PX0, PY0, PX1, PY1), 44, fill=PANEL)
    text_c(d, 208, f'Match {n:02d} of {count}', CAP(70), GREEN)
    im.paste(card, (CX, CY))
    text_c(d, 1418, f'{mat} mat', ITAL(58), RED)
    return im


def turn(page_a, page_b, p):
    """page_a lifts from the right edge and turns over its left edge, revealing page_b (book page). p 0..1"""
    th = ease(p) * math.pi / 2
    out = page_b.copy()
    region = page_a.crop((PX0, PY0, PX1, PY1)); w, h = region.size
    k = math.cos(th); grow = 0.07 * math.sin(th)
    if k > 0.02:
        nw = max(2, round(w * k)); dy = round(h * grow / 2)
        # quad: left edge fixed, right edge shorter in x and taller (coming toward the viewer)
        q = region.resize((nw, h), Image.BICUBIC)
        m = Image.new('L', q.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, q.size[0] - 1, q.size[1] - 1), 44, fill=255)
        shade = Image.new('RGB', q.size, (60, 50, 40)); q = Image.composite(Image.blend(q, shade, 0.35 * math.sin(th)), shade, Image.new('L', q.size, 255))
        sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((PX0 + nw, PY0 + 20, PX0 + nw + 60, PY1 - 20), fill=int(110 * math.sin(th)))
        out.paste((40, 40, 60), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)))
        out.paste(q, (PX0, PY0), m)
    return out


# ---------- A3 wall: 2 columns of 4:5 cards, 500x625, gap 30, drifting up; heading on a cream pill
def wall_frames(cards, t_total, base_fn, title):
    cw, ch, g = 500, 625, 28; x0 = (W - 2 * cw - g) // 2
    ims = [c.resize((cw, ch), Image.LANCZOS) for c in cards]
    rows = math.ceil(len(ims) / 2); wall_h = rows * ch + (rows - 1) * g
    top0, top1 = 300, min(300, 1560 - wall_h)   # scroll so the last row ends above the link bar
    frames = []
    nf = round(t_total * FPS)
    for i in range(nf):
        t = i / FPS; im = base_fn(t); d = ImageDraw.Draw(im)
        top = top0 + (top1 - top0) * ease((t - 1.2) / max(0.1, t_total - 2.2))
        for j, c in enumerate(ims):
            r, col = divmod(j, 2); y = round(top + r * (ch + g)); x = x0 + col * (cw + g)
            a = ease((t - 0.12 * j) / 0.35)     # pop in one by one
            if a <= 0 or y > 1560 or y + ch < 280: continue
            s = 0.9 + 0.1 * a; cc = c.resize((round(cw * s), round(ch * s)), Image.LANCZOS)
            sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x + 8, y + 14, x + cw + 8, y + ch + 14), fill=int(70 * a))
            im.paste((140, 155, 180), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
            cut = Image.new('L', cc.size, int(255 * a))
            im.paste(cc, (x + (cw - cc.size[0]) // 2, y + (ch - cc.size[1]) // 2), cut)
        # heading plate over the wall's top edge, always readable; wall clipped under it and above the link bar
        band = base_fn(t).crop((0, 0, W, 280)); im.paste(band, (0, 0))
        lo = base_fn(t).crop((0, 1590, W, H)); im.paste(lo, (0, 1590))
        d = ImageDraw.Draw(im); d.rounded_rectangle((90, 180, 990, 270), 45, fill=PANEL)
        text_c(d, 190, title, CAP(56), GREEN)
        frames.append(im)
    return frames


# ---------- Find Your Mat-ch section from the old reel: frames whose heading band matches ref_t
def decode(mp4, a=None, b=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(a)] if a is not None else []) + ['-i', mp4] + (['-t', str(b - a)] if b is not None else []) + \
          ['-vf', f'fps={FPS},scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def fym_section(f):
    a, b = f['search']; fr = decode(str(R / f['mp4']), a, b)
    ref = decode(str(R / f['mp4']), f['ref_t'], f['ref_t'] + 0.04)[0][60:420].astype(int)
    diff = np.array([np.abs(x[60:420].astype(int) - ref).mean() for x in fr])
    ok = np.where(diff < 6)[0]; i0, i1 = ok.min(), ok.max()
    print(f'FYM section: {a + i0 / FPS:.2f}-{a + i1 / FPS:.2f}s ({i1 - i0 + 1} frames)')
    k = 1590 / H; w, h = round(W * k), round(H * k); xo = (W - w) // 2
    outf = []
    for x in fr[i0:i1 + 1]:
        im = Image.fromarray(x); bg = Image.new('RGB', (W, H), tuple(int(v) for v in np.median(x[:, 30:60].reshape(-1, 3), 0)))
        bg.paste(im.resize((w, h), Image.LANCZOS), (xo, 0)); outf.append(bg)
    return outf


def fit_end(im):  # same fit as album_template_reel.py: logo row stays at y ~170, the card clears the link bar
    A = np.asarray(im).astype(float); bgrow = np.median(A[:, 5:40], axis=1)
    k = 0.876; w, h = round(W * k), round(H * k); x0, y0 = (W - w) // 2, round(170 - 254 * k)
    can = np.empty((H, W, 3)); src_rows = np.clip(((np.arange(H) - y0) / k).astype(int), 0, H - 1); can[:] = bgrow[src_rows][:, None, :]
    c = Image.fromarray(can.round().astype('uint8')); c.paste(im.resize((w, h), Image.LANCZOS), (x0, y0)); return c


def dissolve(enc, a, b, n):
    for i in range(n): enc.add_image(Image.blend(a, b, (i + 1) / (n + 1)))


enc = Encoder(out, crf=12)
FADE = round(0.35 * FPS)
cover = Image.open(R / spec['cover']).convert('RGB'); assert cover.size == (W, H)
NC = round(1.4 * FPS)
for i in range(NC): enc.add_image(push(cover, i / NC))
last = push(cover, 1.0)
cards = [load_img(c['img']).convert('RGB').resize((CW, CH), Image.LANCZOS) for c in spec['cards']]
T = 0.0
if spec['mode'] == 'flip':
    HOLD, TURN = round(0.62 * FPS), round(0.30 * FPS)
    pages = []
    for c, info in zip(cards, spec['cards']):
        pages.append(lambda t, c=c, info=info: flip_page(background(t), c, info['n'], spec['count'], info['mat']))
    first = pages[0](0); dissolve(enc, last, first, FADE); t = FADE / FPS
    for j, pg in enumerate(pages):
        for i in range(HOLD if j else HOLD + 6): enc.add_image(pg(t)); t += 1 / FPS
        if j + 1 < len(pages):
            for i in range(TURN): enc.add_image(turn(pg(t), pages[j + 1](t), (i + 1) / TURN)); t += 1 / FPS
    last = pg(t)
else:
    fr = wall_frames([load_img(c['img']).convert('RGB') for c in spec['cards']], spec.get('wall_s', 7.0), background, spec['wall_title'])
    dissolve(enc, last, fr[0], FADE)
    for im in fr: enc.add_image(im)
    last = fr[-1]
fy = fym_section(spec['fym'])
dissolve(enc, last, fy[0], FADE)
for im in fy: enc.add_image(im)
endf = [fit_end(Image.fromarray(x)) for x in decode(str(R / spec['endcard']))]
dissolve(enc, fy[-1], endf[0], FADE)
for im in endf: enc.add_image(im)
enc.close()
print('wrote', out, enc.n, 'frames', f'{enc.n / FPS:.1f}s')
