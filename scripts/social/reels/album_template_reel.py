#!/usr/bin/env python3
"""ALBUM REEL ON THE LOCKED TEMPLATE (Main Dec 11 8:08pm; Tiffany "Ding ding ding" on the Nov 19 Dear Santa reel,
assets/social/templates/album-reel-TEMPLATE-dear-santa-nov19.mp4; docs/FYM-REEL-RULES.md last line).
The template: Find Your Mat-ch app demo for the set -> "Need inspiration? Browse the album." -> wall of the album's real MATCH CARDS
-> "Match NN of N" cards one by one -> stacking into a deck -> live counts -> end card (Comment MATCH, ticker of partner logos).
Her one open note on it (Nov 20, HQ posts/2026-11-19-dear-santa-reel): "This reel is supposed to have a cover card intro like the others".
This script adds that: the album's tall cover card (1080x1920) with a slow push-in, then a short cross-dissolve into the body.
Body = the template itself (Dear Santa) or the album's own reel built on it (the Nov 20-24 sister reels in assets/social/hq-blobs/).
Encoded ONCE with scripts/social/reels/encode_hq.py (the body is decoded and passed through the same encode).
--cta WORD  swaps the 5-letter keyword on the template end card pill ("COMMENT MATCH FOR THE LINK") for WORD (e.g. ALBUM for the
12 Days series, whose caption and stories say Comment / Reply ALBUM). Same Bitter 600, same box (x 428-571, y 1012-1037); the pill's
fade-in is followed frame by frame (opacity measured against the finished card).
--endcard MP4  (Dec 12, FYM-REEL-RULES "END CARD, set in stone"): REPLACES the body's old holiday end card (slow rows that don't fill the
frame) with MP4 (scripts/social/reels/holiday_endcard.py). The cut is found, not guessed: the near-empty moment between the stats and the
old end card, in the last 5 to 3 s of the body. The new card is scaled to 0.876 and lifted so its content runs y 170-1610: the link bar
(x 240-840, y 1620-1740) stays clear in every frame (ONE reel file that also works as a story).
Usage: album_template_reel.py <tall_cover.jpg> <body.mp4> <out.mp4> [--cover-s 1.4] [--fade-s 0.35] [--cta ALBUM | --endcard end.mp4]"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from encode_hq import Encoder, W, H, FPS

a = sys.argv
# rules that landed in the last 48 h are printed first, so a build never runs on an ask the rules file has already corrected (Dec 12 miss)
_new = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'log', '--since=48 hours ago', '-p', '--format=', '--', '../../../docs/FYM-REEL-RULES.md'],
                      capture_output=True, text=True).stdout
_new = [l[1:] for l in _new.splitlines() if l.startswith('+') and not l.startswith('+++') and len(l) > 40]
if _new: print('FYM-REEL-RULES added in the last 48 h (read before trusting the build):\n  ' + '\n  '.join(x[:200] for x in _new[-12:]))
arg = lambda k, d: float(a[a.index(k) + 1]) if k in a else d
cover, body, out = a[1], a[2], a[3]
COVER_S, FADE_S = arg('--cover-s', 1.4), arg('--fade-s', 0.35)


def frames(mp4):
    d = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', mp4, '-vf', f'scale={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    sz = W * H * 3
    while True:
        b = d.stdout.read(sz)
        if len(b) < sz: break
        yield Image.frombytes('RGB', (W, H), b)


def push(im, t):  # slow push-in, 1.00 -> 1.04 over the cover hold, centred
    z = 1 + 0.04 * t
    w, h = int(W / z), int(H / z)
    return im.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h)).resize((W, H), Image.LANCZOS)


CTA = a[a.index('--cta') + 1] if '--cta' in a else None
FD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tileprofile/fonts/')


def word_mask(word, x0=428, x1=571, cap=26, track=8):
    f = ImageFont.truetype(FD + 'bitter-latin-600-normal.woff2', 36); hb = f.getbbox('H')
    ws = [f.getbbox(ch) for ch in word]; tot = sum(b[2] - b[0] for b in ws) + track * (len(word) - 1)
    m = Image.new('L', (tot + 4, 60), 0); d = ImageDraw.Draw(m); x = 2
    for ch, b in zip(word, ws): d.text((x - b[0], 10 - hb[1]), ch, font=f, fill=255); x += b[2] - b[0] + track
    return m.crop((0, 10, tot + 4, 10 + hb[3] - hb[1])).resize((x1 - x0 + 5, cap), Image.LANCZOS)


def cta_fixer(body, word):
    """frame_fn for the end card: on every frame, measure the pill's own interior colour (gap x 414-424 between COMMENT and the word) and how
    far the pill has faded in (darkness of the T of COMMENT, x 392-411, against the finished card), then repaint the word box with that
    interior colour and draw WORD at that opacity. Local, so the template's non-linear fade and the snow do not leave a ghost."""
    mask = word_mask(word)
    lum = lambda r: r @ np.array([0.299, 0.587, 0.114])
    fin = np.asarray(list(frames_tail(body, 0.5))[-1]).astype(float)
    I_f = np.median(lum(fin[1012:1038, 414:425])); D_f = lum(fin[1012:1038, 392:412]).min()
    assert I_f - D_f > 120, 'end card pill not found where the template has it'
    def fn(im, _bg=None):
        A = np.asarray(im).astype(float)
        inner = np.median(A[1012:1038, 414:425].reshape(-1, 3), axis=0)
        al = float(np.clip((lum(inner) - lum(A[1012:1038, 392:412]).min()) / (I_f - D_f), 0, 1))
        if al < 0.03: return im
        im = im.copy(); d = ImageDraw.Draw(im)
        d.rectangle((424, 1008, 575, 1041), fill=tuple(int(x) for x in inner))
        col = tuple(int(inner[k] * (1 - al) + (43, 78, 62)[k] * al) for k in range(3))
        im.paste(Image.new('RGB', mask.size, col), (426, 1012), mask)
        return im
    return fn


def frames_tail(mp4, secs):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
    d = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(max(0, dur - secs)), '-i', mp4, '-vf', f'scale={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    sz = W * H * 3
    while True:
        b = d.stdout.read(sz)
        if len(b) < sz: break
        yield Image.frombytes('RGB', (W, H), b)


ENDCARD = a[a.index('--endcard') + 1] if '--endcard' in a else None


def find_cut(mp4):
    """first frame where the OLD end card's logo (top centre, y 180-340) starts to appear, in the last 7 s; the body is cut there so
    nothing of the old card shows (it fades in over the stats)"""
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(dur - 7), '-i', mp4, '-vf', f'scale=540:960,fps={FPS}',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3).astype(int)
    last = fr[-1]; band = (slice(90, 170), slice(220, 320))
    ref = np.abs(last[band] - fr[-1][5:15, 5:15].reshape(-1, 3).mean(0)).sum(2) > 60   # logo pixels on the finished card
    assert ref.sum() > 300, 'old end card logo not found'
    bgc = np.median(fr[:, 5:15, 5:15].reshape(len(fr), -1, 3), axis=1)
    on = np.array([(np.abs(f[band] - bgc[i]).sum(2) > 18)[ref].mean() for i, f in enumerate(fr)])   # logo pixels that differ from the background at all
    j = len(on) - 1
    while j > 0 and on[j - 1] > 0.10: j -= 1
    return int(round((dur - 7) * FPS)) + j


def fit_end(im):
    A = np.asarray(im).astype(float); bgrow = np.median(A[:, 5:40], axis=1)
    k = 0.876; w, h = round(W * k), round(H * k); x0, y0 = (W - w) // 2, round(170 - 254 * k)
    can = np.empty((H, W, 3)); src_rows = np.clip(((np.arange(H) - y0) / k).astype(int), 0, H - 1); can[:] = bgrow[src_rows][:, None, :]
    c = Image.fromarray(can.round().astype('uint8')); c.paste(im.resize((w, h), Image.LANCZOS), (x0, y0)); return c


fix = cta_fixer(body, CTA) if CTA else None
cv = Image.open(cover).convert('RGB')
assert cv.size == (W, H), f'cover must be 1080x1920 (tall reel cover), got {cv.size}'
enc = Encoder(out)
nc, nf = int(COVER_S * FPS), int(FADE_S * FPS)
for i in range(nc): enc.add_image(push(cv, i / (nc + nf)))
last = push(cv, 1.0)
NB = int(round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', body], capture_output=True, text=True).stdout) * FPS))
END0 = NB - int(5.0 * FPS)            # the end card lives in the last ~4 s of the template; never touch earlier scenes
CUT = find_cut(body) if ENDCARD else NB
prev = None
for i, fr in enumerate(frames(body)):
    if i >= CUT: break
    if fix and i >= END0:
        fr = fix(fr)
    enc.add_image(Image.blend(last, fr, (i + 1) / (nf + 1)) if i < nf else fr); prev = fr
if ENDCARD:
    for j, fr in enumerate(frames(ENDCARD)):
        fr = fit_end(fr)
        enc.add_image(Image.blend(prev, fr, (j + 1) / (nf + 1)) if j < nf else fr)
    print('old end card cut at', f'{CUT / FPS:.2f}s of the body')
enc.close()
print(out, f'{enc.n / FPS:.1f}s')
