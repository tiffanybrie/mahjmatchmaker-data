#!/usr/bin/env python3
"""Year of the Goat, ROUND 2: the STORY that goes with the middle post (Tiffany Dec 10: "a STORY that fills the frame with all the OMM mats,
like the earlier moving-carousel ones: Year of the Goat: versatile birchwood backs + 52 Pantone colors ... something OMM would share").
Four rows of her Oh My Mahjong matches (full mats, current and retired, no numbers) slide across the whole frame in opposite directions,
edge to edge and top to bottom; the plate in the middle carries Oh My Mahjong's logo, the set name, the line, and the real tiles.
Out: assets/social/year-of-the-goat-launch/middle/omm-mats-story.mp4 (8s loop, 1080x1920, silent) + omm-mats-story.jpg (the still).
ROUND 3 (Dec 10 10:41pm): "definitely not bad", layout and motion stay EXACTLY; only the dark plum ground goes. Two light colourways for her
to pick, the same two as the middle post: LILAC (ties to the lavender chest) and NEUTRAL (warm cream). Out: omm-mats-story-<way>.mp4 + .jpg.
Usage: python3 scripts/social/goat_r2/middle_story.py [--still] [lilac|neutral]"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tileprofile')
from common import css, url, R
from playwright.sync_api import sync_playwright
B = R + 'assets/social/year-of-the-goat-launch/'; A = B + 'r2/'; D = json.load(open(A + 'data.json')); M = {d['n']: d for d in D['mats']}
OMM = [M[n] for n in D['omm']]; TMP = os.environ.get('GOAT_TMP', '/home/claude/goat4/tmp/html/'); os.makedirs(TMP, exist_ok=True)
u = lambda p: url(A + p); PINK, NAVY = '#c8325f', '#054689'
WAYS = {'lilac': dict(bg='#e8dff1', b1='#f9d9c8', b2='#fbe6da', sub='#4a3f74', cap=PINK, sh='rgba(70,40,110,.24)'), 'neutral': dict(bg='#f8f1e6', b1='#f9d9c8', b2='#dbe6cd', sub='#3c4f73', cap='#55733f', sh='rgba(90,60,30,.22)')}   # 10:55pm: peach (+ green) accents behind the plate
SZ, GAP = 300, 16; ROWS = [OMM[0:6], OMM[5:11], OMM[10:16], OMM[15:21]]   # every mat appears; rows overlap by one so each row is 6 wide
YS = [14, 14 + SZ + GAP, 1920 - 14 - 2 * SZ - GAP, 1920 - 14 - SZ]          # two rows above the plate, two below: the frame is full top to bottom
def row(ms, y, i, C):
    cells = ''.join(f'<div style="flex:none;width:{SZ}px;height:{SZ}px;border-radius:22px;background:url({u(d["img"])}) center/cover;box-shadow:0 8px 18px {C["sh"]};position:relative">'
                    + (f'<div style="position:absolute;left:10px;bottom:10px;background:rgba(5,70,137,.94);color:#fff;font:700 17px Bit;letter-spacing:.1em;padding:5px 12px;border-radius:99px">RETIRED</div>' if d['retired'] else '') + '</div>' for d in ms * 2)
    return f'<div class="row" data-i="{i}" style="position:absolute;left:0;top:{y}px;display:flex;gap:{GAP}px;will-change:transform">{cells}</div>'
tiles = ''.join(f'<img src="{u("t/" + k + ".png")}" style="height:128px;filter:drop-shadow(0 6px 8px rgba(60,40,70,.28))">' for k in ('dot-7', 'flower-1', 'bam-1', 'joker-1', 'dragon-green', 'back-1'))
def page(C): return f"""<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1920, '#887295')} html,body{{background:{C['bg']}}}</style></head><body>
<div style="position:absolute;right:-260px;top:520px;width:760px;height:760px;border-radius:50%;background:{C['b1']}"></div><div style="position:absolute;left:-300px;top:820px;width:700px;height:700px;border-radius:50%;background:{C['b2']}"></div>
{''.join(row(ms, y, i, C) for i, (ms, y) in enumerate(zip(ROWS, YS)))}
<div style="position:absolute;left:0;right:0;top:{YS[1] + SZ + 26}px;height:{YS[2] - YS[1] - SZ - 52}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<img src="{url('scripts/covers/holiday/omm_live.png')}" style="height:128px">
<div class="cap" style="font-size:108px;line-height:1;color:{NAVY};margin-top:22px">Year of the Goat</div>
<div class="pf" style="font-size:47px;line-height:1.18;color:{C['sub']};margin-top:16px">versatile birchwood backs<br>+ 52 Pantone colors</div>
<div style="display:flex;gap:14px;margin-top:26px">{tiles}</div>
<div style="font:700 25px Bit;letter-spacing:.16em;text-transform:uppercase;color:{C['cap']};margin-top:28px">Current and retired Oh My Mahjong matches</div>
</div>
<script>const P={(SZ + GAP) * 6};function render(t){{document.querySelectorAll('.row').forEach(r=>{{const i=+r.dataset.i,dir=i%2?1:-1,sp=P/8;let x=(t*sp+i*97)%P;r.style.transform='translateX('+(dir<0?-x:x-P)+'px)'}})}}render(0)</script></body></html>"""
hp = TMP + 'middle-story.html'; os.makedirs(B + 'middle', exist_ok=True)
only = [a for a in sys.argv[1:] if a in WAYS] or list(WAYS)
for way in only:
    open(hp, 'w').write(page(WAYS[way])); O = B + f'middle/omm-mats-story-{way}'
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + hp); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.evaluate('render(1.3)'); pg.screenshot(path=O + '.jpg', type='jpeg', quality=93)
        if '--still' not in sys.argv:
            ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '25', '-movflags', '+faststart', O + '.mp4'], stdin=subprocess.PIPE)
            for f in range(240): pg.evaluate('t=>render(t)', f / 30); ff.stdin.write(pg.screenshot(type='jpeg', quality=95))
            ff.stdin.close(); assert ff.wait() == 0
        b.close()
    print(O + '.mp4')
