#!/usr/bin/env python3
"""Layout lint for every social graphic and video (docs/social/LAYOUT-RULES.md, Tiffany Dec 11 2026). Run before anything reaches her.
Usage: python3 scripts/social/layout_lint.py --format story|reel|story-link|feed <file.jpg|png|mp4> [...]      exit 1 on any FAIL
  video: sampled every 0.5s. A sidecar <file>.lines.json (scripts/social/textfit.py line boxes) adds the orphan / false-break / alignment checks.
  --ignore-end S: skip the last S seconds of a video (an approved end card that is not ours to re-lay).
Checks (1080x1920 numbers scale with the file):
  TOP BAND      story/reel: the first content row is below y 300 (a colour block with nothing in it above the headline); feed: below 13% of the height
  TEXT MARGIN   text (OCR, confident words only) inside the top 10% or bottom 10% of a story/reel, or in the reel's right button strip
                (x > 960, y 1100-1700). story-link: the bottom is the link band (y >= 1480), text must stay out of the LINK ZONE (x 240-840, y 1500-1640)
  FOCAL LOW     centre of mass of the content (pixels that differ from the frame's ground colour) is below 60% of the height
  SIDE MARGINS  left and right margins of the content differ by more than 8% of the width (only when the content is not full-bleed)
  from the sidecar: ORPHAN, FALSE BREAK, MIXED ALIGNMENT
  LINK ZONE     reel (Dec 11 12:39am, "ONE reel file that also works as a story"): no text of ours inside the link bar x 240-840, y 1620-1740 in any frame
OUR text vs PRODUCT print: with a sidecar, the margin / button-strip / link-zone checks use the sidecar's line boxes (the text WE set), so words
printed on products (JOKER on a tile, DRAGON on a mat, anything inside a match card or an app screen) are not text violations. Without a
sidecar the checks fall back to OCR and skip the PRODUCT_WORDS list.
Full-bleed photo frames have no ground colour: TOP BAND / FOCAL / SIDE MARGINS pass by construction there; TEXT MARGIN still applies."""
import sys, os, json, subprocess, tempfile
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from textfit import problems
def ground(a):
    """the frame's ground colour = the most common colour on its border; None when the border is a photo (full-bleed)"""
    b = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)]); q = (b // 8).astype(int)
    key = q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]; vals, cnt = np.unique(key, return_counts=True); k = vals[cnt.argmax()]
    if cnt.max() / len(key) < .30: return None
    return b[key == k].mean(0)
def ocr_words(im):
    try:
        import pytesseract
        d = pytesseract.image_to_data(im, output_type=pytesseract.Output.DICT, config='--psm 11')
    except Exception: return []
    return [(d['text'][i].strip(), d['left'][i], d['top'][i], d['width'][i], d['height'][i]) for i in range(len(d['text']))
            if d['text'][i].strip().isalpha() and len(d['text'][i].strip()) >= 4 and float(d['conf'][i]) >= 80]
PRODUCT_WORDS = {'JOKER', 'JOKE', 'DRAGON', 'DRAGONS', 'FLOWER', 'SEASON', 'EAST', 'WEST', 'NORTH', 'SOUTH', 'RETIRED'}
ZONE = (240, 1620, 840, 1740)   # the thin LINK BAR (refined Dec 11 12:49am; was y 1540-1700)
def text_fails(cx, cyy, t, fmt):
    f = []
    if cyy < 192: f.append(f'TEXT MARGIN: "{t}" in the top 10% (y {round(cyy)})')
    if fmt == 'story-link':
        if 240 < cx < 840 and 1500 < cyy < 1640: f.append(f'TEXT MARGIN: "{t}" inside the link zone')
    elif cyy > 1728: f.append(f'TEXT MARGIN: "{t}" in the bottom 10% (y {round(cyy)})')
    if fmt == 'reel' and cx > 960 and 1100 < cyy < 1700: f.append(f'TEXT MARGIN: "{t}" in the reel button strip')
    if fmt == 'reel' and ZONE[0] < cx < ZONE[2] and ZONE[1] < cyy < ZONE[3]: f.append(f'LINK ZONE: "{t}" inside the link bar x 240-840, y 1620-1740')
    return f
def lint_image(im, fmt, do_ocr=True):
    im = im.convert('RGB'); W, H = im.size; a = np.asarray(im).astype(float); sy = H / (1920.0 if fmt != 'feed' else H); fails = []
    Hc = int(1480 * sy) if fmt == 'story-link' else H           # story-link: the band under y 1480 is the link sticker's home, not content
    g = ground(a[:Hc])
    if g is not None:
        diff = np.abs(a[:Hc] - g).sum(2) > 40; rows = diff.mean(1) > .004; cols = diff.mean(0) > .004
        if rows.any():
            top = int(np.argmax(rows)); lim = 300 * sy if fmt != 'feed' else .13 * H
            if top > lim: fails.append(f'TOP BAND: nothing above y {round(top / sy)} (limit {round(lim / sy)})')
            ys = np.arange(Hc)[:, None]; cy = (diff * ys).sum() / max(diff.sum(), 1) / H   # against the whole frame, also for story-link
            if cy > .60: fails.append(f'FOCAL LOW: content centre of mass at {round(cy * 100)}% of the height (limit 60%)')
            if cols.any():
                l = int(np.argmax(cols)); r = W - 1 - int(np.argmax(cols[::-1]))
                if l > 4 and (W - 1 - r) > 4 and abs(l - (W - 1 - r)) > .08 * W: fails.append(f'SIDE MARGINS: left {l}px vs right {W - 1 - r}px')
    if do_ocr and fmt != 'feed':
        for t, x, y, w, h in ocr_words(im):
            if t.upper() in PRODUCT_WORDS: continue
            fails += text_fails((x + w / 2) / sy, (y + h / 2) / sy, t, fmt)
    return fails
def lint(path, fmt, ignore_end=0.0):
    out = []; side = path + '.lines.json'; boxes = json.load(open(side)) if os.path.exists(side) else None
    if path.lower().endswith(('.mp4', '.mov')):
        dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode())
        with tempfile.TemporaryDirectory() as d:
            subprocess.check_call(['ffmpeg', '-v', 'error', '-i', path, '-t', str(max(.5, dur - ignore_end)), '-vf', 'fps=2', '-q:v', '3', d + '/%04d.jpg'])
            seen = {}
            for i, f in enumerate(sorted(os.listdir(d))):
                for x in lint_image(Image.open(d + '/' + f), fmt, do_ocr=boxes is None): seen.setdefault(x, i * .5)
            out = [f'{x}  (first at {t:.1f}s)' for x, t in seen.items()]
    else: out = lint_image(Image.open(path), fmt, do_ocr=boxes is None)
    if boxes is not None:
        for b in boxes:                      # the text WE set, line by line (product print is not in the sidecar)
            for ln in b['lines']:
                x0, y0, x1, y1 = ln['box']
                if fmt == 'reel' and x0 < ZONE[2] and x1 > ZONE[0] and y0 < ZONE[3] and y1 > ZONE[1]: out.append(f'LINK ZONE: "{b["text"][:50]}" overlaps the link bar x 240-840, y 1620-1740')
                else: out += [x.replace('"' + 'T' + '"', '') for x in text_fails((x0 + x1) / 2, (y0 + y1) / 2, b['text'][:50], fmt)]
        out += problems(boxes)
    return sorted(set(out), key=out.index)
if __name__ == '__main__':
    a = sys.argv[1:]; fmt = a[a.index('--format') + 1]; ig = float(a[a.index('--ignore-end') + 1]) if '--ignore-end' in a else 0.0
    files = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] not in ('--format', '--ignore-end'))]; bad = 0
    for f in files:
        r = lint(f, fmt, ig); bad += bool(r); print(('FAIL ' if r else 'PASS ') + f)
        for x in r: print('     ' + x)
    sys.exit(1 if bad else 0)
