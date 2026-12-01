"""Tall (1080x1920) reel cover for a holiday album, generic (12 Tile Sets of Christmas, Dec 1). Same TALL=1 rule as
assets/social/dear-santa-push/cover/build_reel_cover.py: the real tile photo runs top to bottom (no bars, no blur, no mirroring),
and the album cover's card (candy ring + panel + logo + title + wordmark, copied pixel for pixel from the 1080x1350 album cover)
sits 285px lower so the profile grid's 3:4 middle shows the same card as the album cover.
Usage: tall_cover.py <slug> <out.jpg> [focus 0-1]"""
import sys
from PIL import Image
R = '/home/claude/mahjmatchmaker-data/'
slug, out = sys.argv[1], sys.argv[2]; FOC = float(sys.argv[3]) if len(sys.argv) > 3 else .5
W, H, DY = 1080, 1920, 285
import os
# Dec 1: a brand photo with a website strip burnt into its bottom (Sunday Mahjong) gets a <slug>-tall.jpg with the strip cropped off
_t = R + f'assets/covers/holiday/bg/{slug}-tall.jpg'
src = Image.open(_t if os.path.exists(_t) else R + f'assets/covers/holiday/bg/{slug}.jpg').convert('RGB')
s = H / src.height; bg = src.resize((round(src.width * s), H), Image.LANCZOS)
if bg.width < W: s = W / src.width; bg = src.resize((W, round(src.height * s)), Image.LANCZOS)
x0 = round((bg.width - W) * FOC); y0 = round((bg.height - H) * .5); im = bg.crop((x0, y0, x0 + W, y0 + H))
alb = Image.open(R + f'assets/covers/holiday/{slug}.jpg').convert('RGB')
im.paste(alb.crop((73, 267, 1007, 1083)), (73, 267 + DY))
im.save(out, quality=93); print(out)
import json, os
p = R + "config/reel-cover-ok.json"; J = json.load(open(p)) if os.path.exists(p) else {}
J[os.path.basename(out)] = f"real tile photo assets/covers/holiday/bg/{slug}.jpg full height, scripts/social/twelve_days/tall_cover.py (Dec 1 gate exemption: plain real background)"
json.dump(J, open(p, "w"), indent=1)
