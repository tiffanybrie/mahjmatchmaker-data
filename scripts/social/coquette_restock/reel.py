#!/usr/bin/env python3
"""Coquette (LoveShackFancy x Oh My Mahjong) RESTOCK reel, Dec 15 2026 (Tiffany Dec 14 5:55pm: a reel, built like the Goat set; NOT ep13).
Scenes: restock hook on OMM's tile photo -> album cover -> album flip of 8 real album match cards whose OMM mat is current on
ohmymahjong.com (Fleur restocks with the tiles) -> Find Your Mat-ch running live with Coquette (real swipes, white phone) -> approved end card.
Neutral off-white ground, headlines on the background, no card numbers, link-sticker lane (x240-840, y1620-1740) clear, text from y>=330 so every headline sits inside Instagram's 4:5 feed crop (y285-1635) and clear of the account name overlay (Tiffany's Dec 15 12:46pm screenshots: headlines at y200 ran under her username in the feed).
Usage: reel.py <workdir with cards/ rec2/ end/> <out.mp4> [--stills]"""
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
sys.path.insert(0, R + 'scripts/social/reels'); from encode_hq import Encoder, gate
WD, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2]; STILLS = '--stills' in sys.argv
W, H, FPS = 1080, 1920, 30
BG, NAVY, PINK, INK = (251, 246, 239), (5, 70, 137), (214, 96, 140), (31, 58, 107)
F = lambda n, s: ImageFont.truetype(R + 'assets/fonts/' + n, s)
CAP = lambda s: F('Caprasimo.ttf', s); ITAL = lambda s: F('PlayfairDisplay-BoldItalic.ttf', s); BIT = lambda s: F('bitter-latin-700-normal.woff2', s)
ease = lambda x: (lambda x: x * x * (3 - 2 * x))(min(max(x, 0), 1))
def ctext(d, y, s, font, fill, maxw=960):
    while d.textlength(s, font=font) > maxw: font = font.font_variant(size=font.size - 2)
    l, t, r, b = d.textbbox((0, y), s, font=font); d.text(((W - (r - l)) / 2 - l, y), s, font=font, fill=fill); return b
def pill(d, y, s, bg=PINK, fg=(255, 255, 255)):
    f = BIT(34); w = d.textlength(s, font=f) + 72; x = (W - w) / 2
    d.rounded_rectangle((x, y, x + w, y + 68), 34, fill=bg); d.text((x + 36, y + 12), s, font=f, fill=fg)
def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255); return m
def shadow_paste(base, im, xy, r=28):
    x, y = xy; d = ImageDraw.Draw(base, 'RGBA')
    for k in range(10, 0, -1): d.rounded_rectangle((x - k, y - k + 10, x + im.size[0] + k, y + im.size[1] + k + 10), r + k, fill=(30, 20, 40, 5))
    base.paste(im, xy, rounded(im, r))
L = R + 'assets/launches/omm-loveshackfancy-restock/'
pile = Image.open(L + 'loveshackfancy-coquette-mahjong-tiles-05.jpg').convert('RGB')
cover = Image.open(R + 'assets/covers/albums/uniform-v3/coquette.jpg').convert('RGB')
NAMES = [('Fleur', 'LoveShackFancy x Oh My Mahjong'), ('Chantilly', 'Oh My Mahjong'), ('Jade', 'Oh My Mahjong'), ('Anastasia', 'Oh My Mahjong'),
         ('Luna', 'Oh My Mahjong'), ('Isla', 'Oh My Mahjong'), ('Capri', 'Oh My Mahjong'), ('Birdie Green', 'Oh My Mahjong')]
cards = [Image.open(WD + f'cards/{i+1:02d}.jpg').convert('RGB').resize((840, 1050), Image.LANCZOS) for i in range(8)]
meta = json.load(open(WD + 'rec2/meta.json')); ts = [t - meta['ts'][0] for t in meta['ts']]; rec = sorted(glob.glob(WD + 'rec2/f/*.jpg'))
REC_END = meta['marks'][3][1] - 0.05   # stop just before the 4th tap: Chantilly loved, Vivara passed, Jade loved, Anastasia on screen

def s_hook(t, D):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    a = ease(t / 0.5)
    pill(d, 330 - round(30 * (1 - a)), 'BACK IN STOCK')
    ctext(d, 412, 'Coquette', CAP(140), NAVY)
    ctext(d, 572, 'LoveShackFancy x Oh My Mahjong', ITAL(54), PINK)
    ctext(d, 648, 'Wednesday 12/16 · 10am Central', BIT(44), INK)
    s = 1.0 + 0.06 * t / D; bw, bh = 1000, 850; sc = max(bw / pile.size[0], bh / pile.size[1]) * s
    p = pile.resize((round(pile.size[0] * sc), round(pile.size[1] * sc)), Image.BILINEAR)
    cx, cy = p.size[0] // 2, p.size[1] // 2; p = p.crop((cx - bw // 2, cy - bh // 2, cx - bw // 2 + bw, cy - bh // 2 + bh))
    shadow_paste(im, p, (40, 750)); return im
def s_cover(t, D):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    ctext(d, 330, 'Meet her matches', CAP(96), NAVY); ctext(d, 448, 'our Coquette match album', ITAL(56), PINK)
    s = 0.96 + 0.04 * ease(t / 0.6); cw, ch = round(840 * s), round(1050 * s)
    shadow_paste(im, cover.resize((cw, ch), Image.LANCZOS), ((W - cw) // 2, 550 + (1050 - ch) // 2)); return im
PD, FL = 1.25, 0.28
def card_frame(i, sx=1.0):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    ctext(d, 330, 'Some of our favorites', CAP(88), NAVY); ctext(d, 442, 'match mock-ups with Oh My Mahjong mats', ITAL(48), PINK)
    c = cards[i]
    if sx < 0.999: c = c.resize((max(8, round(840 * sx)), 1050), Image.BILINEAR)
    shadow_paste(im, c, ((W - c.size[0]) // 2, 550)); return im
def s_flip(t, D):
    i = min(int(t / PD), 7); u = t - i * PD
    if u > PD - FL / 2 and i < 7: return card_frame(i, 1 - ease((u - (PD - FL / 2)) / (FL / 2)) * 0.97)
    if u < FL / 2 and i > 0: return card_frame(i, 0.03 + ease(u / (FL / 2)) * 0.97)
    return card_frame(i)
def s_fym(t, D):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    ctext(d, 330, 'Now you’re the matchmaker.', CAP(70), NAVY)
    y = ctext(d, 420, 'Find Your Mat-ch at mahjmatchmaker.com', ITAL(42), PINK)
    tt = min(t / D, 1) * REC_END; k = max(j for j, x in enumerate(ts) if x <= tt)
    sw, sh = 498, 1078; fr = Image.open(rec[k]).convert('RGB').resize((sw, sh), Image.LANCZOS)
    bx, by = (W - sw) // 2 - 16, 494; body = Image.new('RGB', (sw + 32, sh + 32), (255, 255, 255))
    dd = ImageDraw.Draw(im, 'RGBA')
    for q in range(14, 0, -1): dd.rounded_rectangle((bx - q, by - q + 8, bx + sw + 32 + q, by + sh + 32 + q + 8), 70 + q, fill=(30, 20, 40, 5))
    im.paste(body, (bx, by), rounded(body, 70)); ImageDraw.Draw(im).rounded_rectangle((bx, by, bx + sw + 31, by + sh + 31), 70, outline=(214, 208, 200), width=3)
    im.paste(fr, (bx + 16, by + 16), rounded(fr, 56)); return im
SC = [(s_hook, 3.2), (s_cover, 2.2), (s_flip, 8 * PD), (s_fym, 6.2)]
if STILLS:
    os.makedirs(WD + 'stills', exist_ok=True)
    for name, fn, D, t in [('hook', s_hook, 3.2, 2.0), ('cover', s_cover, 2.2, 1.5), ('flip1', s_flip, 10, 0.6), ('flipmid', s_flip, 10, PD - 0.06), ('flip5', s_flip, 10, 4 * PD + 0.6), ('fym', s_fym, 6.2, 3.0)]:
        fn(t, D).save(WD + f'stills/{name}.jpg', quality=88)
    sys.exit()
enc = Encoder(OUT)
for fn, D in SC:
    n = round(D * FPS)
    for k in range(n): enc.add_image(fn(k / FPS, D))
enc.add_clip(WD + 'end/endcard.mp4'); enc.close(); print(OUT, enc.n, 'frames', round(enc.n / FPS, 1), 's', gate(OUT))
