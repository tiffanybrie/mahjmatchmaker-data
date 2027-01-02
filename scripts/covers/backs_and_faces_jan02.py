"""Sunday Blues and Miss Darling Tortoise covers, backs on top and faces below, see-through white box: the Cameo Blue / Lilac layout.
Tiffany Sat Jan 2 2027 1:59pm: Sunday cover without the store watermark; Tortoise shows fronts AND backs. Every tile is one of our cut-outs. usage: backs_and_faces_jan02.py sunday|tortoise <out.jpg>"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = '/home/claude/mahjmatchmaker-data/'; w, out = sys.argv[1:3]; S = 2; T = '/home/claude/cov2/'
L = lambda im, s: im.resize(s, Image.LANCZOS)
def rnd(im, rad=26):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], rad, fill=255); im = im.convert('RGBA'); im.putalpha(Image.fromarray(np.minimum(np.asarray(m), np.asarray(im.split()[3])))); return im
if w == 'sunday':
    F = R + 'assets/tiles/faces/sunday-blues/cut/'; n = 5; cw, ch, ox, sp, gap = 234, 332, -45, 1070 - 332, 9; ground = (206, 217, 230)
    face = lambda k: (lambda im: im.crop(im.split()[3].point(lambda v: 255 * (v > 40)).getbbox()))(Image.open(F + k + '.png').convert('RGBA'))
    backs = [face('back-%02d' % k) for k in (14, 7, 21, 17, 12, 30, 9, 24, 19, 11, 26, 16, 8, 31, 28)]
    rows = [['crak-8', 'dot-1', 'bam-7', 'wind-north', 'dot-8'], ['bam-1', 'dragon-red', 'joker', 'dragon-green', 'flower']]
    ink, title, lh = '#1d3a5f', 'Sunday Blues<br>Tiles', '165'; lg = Image.open(R + 'scripts/covers/holiday/sunday_white.png').convert('RGBA')
else:
    F = R + 'assets/tiles/faces/miss-darling-tortoise/'; n = 6; cw, ch, ox, sp, gap = 195, 270, -45, 675, 5; ground = (72, 50, 38)
    A = Image.open(R + 'assets/covers/drafts-jan02/tortoise-backs-source.jpg').convert('RGB'); backs = []
    for r in (1, 2, 3):
        for c in (1, 2, 3): backs.append(rnd(A.crop((201 + 226.5 * (c - 1) + 3, 229 + 296 * (r - 1) + 2, 201 + 226.5 * c - 3, 229 + 296 * r - 4)).resize((440, 580), Image.LANCZOS), 34))
    backs += [backs[k].transpose(Image.ROTATE_180) for k in (4, 0, 8, 2, 6, 1, 7, 3, 5)]
    face = lambda k: (lambda im: im.crop(im.split()[3].point(lambda v: 255 * (v > 40)).getbbox()))(Image.open(F + k + '.png').convert('RGBA'))
    rows = [['clean/bam-4', 'clean/bam-5', 'card/dot-7', 'card/soap', 'card/wind-north', 'card/crak-8'], ['card/flower-tulips', 'card/dot-1', 'card/joker-b', 'card/bam-7', 'card/wind-east', 'card/flower-vase'], ['card/dragon-red-horse', 'card/bam-1-bird', 'card/joker', 'card/crak-4', 'card/dragon-green-horse', 'card/wind-west']]
    ink, title, lh = '#4a2c20', '<span style="font:700 44px/1.5 Montserrat;letter-spacing:.06em;display:block;margin-bottom:12px">MISS DARLING</span><span>Tortoise</span><br>Tiles', '124'; lg = Image.open('/home/claude/cb/logo-navy.png').convert('RGBA')
im = Image.new('RGBA', (1080 * S, 1350 * S), ground + (255,))
def put(t, c, y):
    t = L(t, ((cw - gap) * S, (ch - gap) * S)); x, y = (ox + c * cw) * S + gap * S // 2, y * S + gap * S // 2
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.paste((20, 24, 34, 90), (x, y + 5 * S), t.split()[3]); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5 * S))); im.alpha_composite(t, (max(x, 0), y)) if x >= 0 and y >= 0 else im.paste(t, (x, y), t)
i = 0; y = sp - ch
while y > -ch:
    for c in range(n): put(backs[i % len(backs)], c, y); i += 1
    y -= ch
for r, row in enumerate(rows):
    for c, k in enumerate(row): put(face(k), c, sp + r * ch)
im.convert('RGB').save(T + w + '-bg.png')
a = np.asarray(lg).copy(); a[..., :3] = tuple(int(ink[k:k + 2], 16) for k in (1, 3, 5)); Image.fromarray(a).save(T + w + '-logo.png')
filt = {'sunday': 'filter:brightness(0) invert(18%) sepia(38%) saturate(1500%) hue-rotate(176deg) brightness(92%)', 'tortoise': 'filter:brightness(0) invert(17%) sepia(33%) saturate(1300%) hue-rotate(336deg) brightness(92%)'}[w]
subprocess.run(['python3', R + 'scripts/covers/album_cover_back.py', T + w + '-bg.png', T + w + '-logo.png', lh, title, '255,255,255', out, '50% 50%', ink, '0', 'dark'], env=dict(os.environ, PANEL_ALPHA='.91', COVER_DARK_FILTER=filt), check=True)
