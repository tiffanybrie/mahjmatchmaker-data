#!/usr/bin/env python3
"""REEL COVER WITH THE CODE (template approved by Tiffany Dec 30 2026 4:17-4:26pm: option A white pill; "MATCH ALBUM" under
our name in place of the small pink Find Your Mat-ch bar).
Usage: reel_cover_code.py <outdir> <set-slug> [<set-slug> ...]
THE BRAND IS NEVER TYPED: it is read from registers/current-assets.json for that set ("make sure the other brand name gets
swapped in ... accidentally giving me the wrong cover for the wrong brand"). Refuses a set whose code_applies is false
(no-code collab) and Tigre de Tartan (never next to "use code").
It changes two places only: the pink bar -> MATCH ALBUM, and a white pill under the panel: "<BRAND> DISCOUNT CODE" / MAHJMATCH.
SELF-CHECK before a file is kept (any fail = no file):
  1 every pixel outside those two places equals the source cover (frame double lines, our name, title, photo untouched)
  2 the pill is read back (OCR): it must say MAHJMATCH and the register's brand name, and no other partner brand's name
  3 the pill sits inside the grid crop (the centre 3:4 of the cover) and keeps a 3% margin
Writes <outdir>/<slug>__<brand-slug>__reel-cover.jpg and <outdir>/manifest.json (slug, brand, file, checks)."""
import sys, os, re, json, subprocess, io, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
CAP = R + 'assets/fonts/CaprasimoMM.ttf'; POP = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
REG = json.load(open(R + 'registers/current-assets.json')); REG = REG if 'beaumont' in REG else REG.get('sets', REG)
BRANDS = sorted({e.get('brand') for e in REG.values() if isinstance(e, dict) and e.get('brand')})
def load(path):
    p = R + path
    if os.path.exists(p): return Image.open(p).convert('RGB')
    raw = subprocess.run(['gh', 'api', '-H', 'Accept: application/vnd.github.raw', f'repos/tiffanybrie/mahjmatchmaker-data/contents/{path}?ref=partner-catalogs-sqsp'], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert('RGB')
def center(d, t, f, y, fill, tr):
    w = sum(f.getlength(c) for c in t) + tr * (len(t) - 1); x = 540 - w / 2
    for c in t: d.text((x, y), c, font=f, fill=fill); x += f.getlength(c) + tr
def fit(t, font, size, tr, maxw):
    while size > 16:
        f = ImageFont.truetype(font, size)
        if sum(f.getlength(c) for c in t) + tr * (len(t) - 1) <= maxw: return f
        size -= 1
    raise SystemExit('text does not fit: ' + t)
def build(slug):
    e = REG.get(slug)
    if not e: return None, [f'{slug}: not in registers/current-assets.json']
    brand = e.get('brand'); path = e.get('reel_cover_tall') or f'assets/covers/albums/reel-tall/{slug}.jpg'   # older sets: the file is there, the register calls its bar old-style
    if not brand: return None, [f'{slug}: no brand in the register']
    if e.get('code_applies') is False: return None, [f'{slug}: {e.get("collab") or "this set"} takes no codes: no code cover']
    if 'tigre' in brand.lower(): return None, [f'{slug}: Tigre de Tartan is never shown next to a code']
    try: src = load(path)
    except Exception: return None, [f'{slug}: no reel cover file at {path}']
    if src.size != (1080, 1920): return None, [f'{slug}: cover is {src.size}, must be 1080x1920']
    a = np.asarray(src).copy(); r, g, b = (a[..., i].astype(int) for i in range(3))
    # the panel = the big flat-ish rectangle behind the title: take its colour from just inside the frame, then its box
    pink = (r > 215) & (g > 70) & (g < 150) & (b > 110) & (b < 185)
    rows = np.where(pink[:, 300:780].sum(1) > 250)[0]
    px0, px1 = 87, 992
    if len(rows) == 0:
        # OLDER TEMPLATE (Dec 30 2026 6:51pm, Jade + Tortoise refused): a plain white line "FIND YOUR MATCH" sits under our
        # name where the pink bar is now. Find that line (the lowest run of white text in the middle of the panel), and the
        # panel's bottom border (a long white rule) under it.
        white = (r > 180) & (g > 180) & (b > 170)
        cnt = white[:, 330:750].sum(1); on = cnt > 6; runs = []; y = 700
        while y < 1700:
            if on[y]:
                y0 = y
                while y < 1700 and (on[y] or on[min(y + 1, 1699)] or on[min(y + 2, 1699)]): y += 1
                runs.append((y0, y - 1))
            y += 1
        rule = np.where(white[:, 140:940].sum(1) > 450)[0]; rule = rule[(rule > 900)]
        if not len(rule): return None, [f'{slug}: no pink bar and no panel border found (cover is not a known reel-cover template)']
        pyb = int(rule.max()); runs = [q for q in runs if q[1] < pyb - 8 and 14 <= q[1] - q[0] <= 60]
        if not runs: return None, [f'{slug}: old template: no small text line found under our name']
        by0, by1 = runs[-1]
        seg = white[by0:by1 + 1].copy()
        side = seg[:, 200:330].sum(1) + seg[:, 750:880].sum(1); seg[side > 120] = False   # rows of the frame's own rule beside the text: not letters
        cc = seg.sum(0) > 0; cc[:340] = False; cc[741:] = False; xl = xr = 540
        while xl > 200 and cc[xl - 44:xl].any(): xl -= 1      # grow out from the centre; a 44px gap ends the line (letter-spaced caps)
        while xr < 880 and cc[xr + 1:xr + 45].any(): xr += 1
        bx = (int(xl), int(by0), int(xr), int(by1))
        if bx[2] - bx[0] > 400: return None, [f'{slug}: old template: the line found is {bx[2] - bx[0]}px wide, not the small line: refusing']
        pc = tuple(int(v) for v in np.median(a[by0 - 12:by0 - 4, bx[0] - 90:bx[0] - 30].reshape(-1, 3), 0))
        py1 = pyb
    else:
        by0, by1 = rows.min(), rows.max()
        if by1 - by0 > 70: return None, [f'{slug}: pink area {by1 - by0}px tall, more than the bar: refusing (would touch our name)']
        on = pink[by0:by1 + 1].sum(0) > (by1 - by0) * .35; xl = xr = 540
        # only the bar itself, grown out from the centre (Dec 30 2026: Juniper has a pink flower tile beside the panel at the same height;
        # it was taken for part of the bar and the frame's bottom right corner was painted over)
        while xl > 150 and on[max(xl - 26, 0):xl].any(): xl -= 1
        while xr < 930 and on[xr + 1:xr + 27].any(): xr += 1
        while not on[xl]: xl += 1
        while not on[xr]: xr -= 1
        bx = (int(xl), by0, int(xr), by1)
        if not 250 < bx[2] - bx[0] < 420: return None, [f'{slug}: the pink bar reads {bx[2] - bx[0]}px wide, not the 380px bar: refusing']
        pc = tuple(int(v) for v in np.median(a[by0 - 6:by0 - 2, bx[0] - 60:bx[0] - 20].reshape(-1, 3), 0))
        # same template on every cover: the panel ends 14 px under the bar; the pill is one fixed size, centred
        py1 = by1 + 14
    m = np.zeros(a.shape[:2], np.uint8); m[bx[1] - 3:bx[3] + 4, bx[0] - 3:bx[2] + 4] = 255
    im = Image.fromarray(cv2.inpaint(a, m, 7, cv2.INPAINT_TELEA)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(POP, 34); bb = f.getbbox('M'); center(d, 'MATCH ALBUM', f, (bx[1] + bx[3]) / 2 - (bb[1] + bb[3]) / 2, (251, 246, 238), 9)
    box = (px0 + 40, py1 + 46, px1 - 40, py1 + 46 + 170)
    s = Image.new('L', im.size, 0); ImageDraw.Draw(s).rounded_rectangle((box[0], box[1] + 10, box[2], box[3] + 10), 85, fill=110)
    im.paste((20, 25, 45), (0, 0), s.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(im); d.rounded_rectangle(box, 85, fill=(255, 255, 255))
    ink = tuple(int(v * .82) for v in pc) if sum(pc) > 380 else pc     # light panels: darken the ink so it reads on white
    line = f'{brand.upper()} DISCOUNT CODE'
    center(d, line, fit(line, POP, 30, 5, box[2] - box[0] - 110), box[1] + 20, ink, 5); center(d, 'MAHJMATCH', ImageFont.truetype(CAP, 84), box[1] + 58, ink, 3)
    return (src, im, bx, box, brand), []
def check(slug, src, out, bx, box, brand):
    P = []; n = np.asarray(out).astype(int); o = np.asarray(src).astype(int); df = np.abs(n - o).max(2)
    df[bx[1] - 6:bx[3] + 7, bx[0] - 6:bx[2] + 7] = 0; df[box[1] - 30:box[3] + 60, box[0] - 40:box[2] + 40] = 0
    if int((df > 24).sum()) > 40: P.append(f'{int((df > 24).sum())} pixels changed outside the two edit places')
    if np.abs(n[bx[1] - 110:bx[1] - 8, 200:880] - o[bx[1] - 110:bx[1] - 8, 200:880]).max() > 24: P.append('our name was touched')
    # read the pill back: the small line and the big word separately, black on white, 3x
    import difflib
    def read(y0, y1):
        c = out.crop((box[0] + 50, box[1] + y0, box[2] - 50, box[1] + y1)).convert('L'); c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS).point(lambda v: 0 if v < 170 else 255)
        buf = io.BytesIO(); c.save(buf, 'PNG')
        return re.sub(r'[^A-Z0-9]', '', subprocess.run(['tesseract', '-', '-', '--psm', '7'], input=buf.getvalue(), capture_output=True).stdout.decode(errors='ignore').upper())
    top, big = read(12, 60), read(56, 160); want = re.sub(r'[^A-Z0-9]', '', brand.upper()) + 'DISCOUNTCODE'
    sim = lambda x, y: difflib.SequenceMatcher(None, x, y).ratio()
    if sim(big, 'MAHJMATCH') < .88: P.append(f'pill does not read MAHJMATCH (read {big!r})')
    if sim(top, want) < .88: P.append(f'pill does not read "{brand} discount code" (read {top!r})')
    for other in BRANDS:
        if other != brand and sim(top, re.sub(r'[^A-Z0-9]', '', other.upper()) + 'DISCOUNTCODE') >= sim(top, want): P.append(f'pill reads closer to another brand: {other}')
    if box[1] < 240 or box[3] > 1680 - 43: P.append(f'pill (y {box[1]}-{box[3]}) is outside the grid crop or its margin')
    return P
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = []; bad = 0
    for slug in sys.argv[2:]:
        res, P = build(slug)
        if res:
            src, im, bx, box, brand = res; fn = f"{slug}__{re.sub(r'[^a-z0-9]+', '-', brand.lower()).strip('-')}__reel-cover.jpg"; fp = os.path.join(out, fn)
            im.save(fp, quality=95, subsampling=0); P = check(slug, src, Image.open(fp).convert('RGB'), bx, box, brand)
            if P: os.remove(fp)
        man.append({'set': slug, 'brand': (REG.get(slug) or {}).get('brand'), 'file': None if P else fn, 'result': 'FAIL' if P else 'PASS', 'problems': P}); bad += bool(P)
        print(('REFUSED ' if P else 'OK      ') + slug + ' | ' + str((REG.get(slug) or {}).get('brand')) + (' | ' + '; '.join(P) if P else ''))
    json.dump(man, open(os.path.join(out, 'manifest.json'), 'w'), indent=1); sys.exit(1 if bad else 0)
