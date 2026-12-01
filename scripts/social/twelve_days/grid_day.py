"""12 Tile Sets of Christmas (Tiffany Dec 1 12:33pm): day-stamped version of a holiday album top-8 grid.
Adds a 'DAY N OF 12' ribbon at the top and swaps the old 'See all N in the album · link in bio' pill for
'Comment ALBUM to see all N' (no link in bio since Nov 23). Usage: python3 grid_day.py <slug> <day>"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
R = '/home/claude/mahjmatchmaker-data/'
G = R + 'assets/social/holiday-album-grids/'
slug, day = sys.argv[1], int(sys.argv[2])
spec = {s['slug']: s for s in json.load(open(G + 'spec.json'))}[slug]
im = Image.open(G + f'{slug}-grid.jpg').convert('RGB'); W, H = im.size; d = ImageDraw.Draw(im)
BG = im.getpixel((20, 20)); PINK = (196, 47, 92); NAVY = (6, 71, 140)
def font(sz, w='Bold'):
    f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf', sz); f.set_variation_by_name(w); return f
# bottom pill: find it (pink run) in the lower band
y0 = None
for y in range(int(H * .8), H):
    row = [im.getpixel((x, y)) for x in range(0, W, 8)]
    if sum(1 for p in row if abs(p[0] - PINK[0]) < 30 and abs(p[1] - PINK[1]) < 30 and abs(p[2] - PINK[2]) < 30) > 20: y0 = y; break
assert y0, 'pill not found'
y1 = y0
while y1 < H and sum(1 for x in range(0, W, 8) if abs(im.getpixel((x, y1))[0] - PINK[0]) < 30 and abs(im.getpixel((x, y1))[1] - PINK[1]) < 30) > 20: y1 += 1
d.rectangle((0, y0 - 6, W, y1 + 6), fill=BG)
txt = f"Comment ALBUM to see all {spec['count']}"
f = font(int((y1 - y0) * .5)); tw = d.textlength(txt, font=f); ph = y1 - y0; pw = tw + ph * 1.2
d.rounded_rectangle(((W - pw) / 2, y0, (W + pw) / 2, y1), radius=ph // 2, fill=PINK)
d.text((W / 2, (y0 + y1) / 2), txt, font=f, fill='white', anchor='mm')
# top ribbon
rt = f"12 TILE SETS OF CHRISTMAS  ·  DAY {day} OF 12"
f2 = font(42, "ExtraBold"); tw = d.textlength(rt, font=f2); rh = 68; rw = tw + 90; ry = 22
d.rounded_rectangle(((W - rw) / 2, ry, (W + rw) / 2, ry + rh), radius=rh // 2, fill=(26, 110, 64))
d.text((W / 2, ry + rh / 2), rt, font=f2, fill='white', anchor='mm')
out = R + f'assets/social/12-days/day{day:02d}-{slug}-grid.jpg'; os.makedirs(os.path.dirname(out), exist_ok=True)
im.save(out, quality=92); print(out)
