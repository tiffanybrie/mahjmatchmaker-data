"""12 Tile Sets of Christmas end card (same candy-cane frame as the advent card). Usage: endcard.py <day> <count> <out.png>"""
import json, sys, os
from playwright.sync_api import sync_playwright
R = '/home/claude/mahjmatchmaker-data'; F = R + '/scripts/social/tileprofile/fonts'
VERB = "Reply" if "--story" in sys.argv else "Comment"; sys.argv = [a for a in sys.argv if a != "--story"]
day, count, out = int(sys.argv[1]), int(sys.argv[2]), os.path.abspath(sys.argv[3])
S = json.load(open(R + '/config/social/12-days.json'))['days']; d = S[day - 1]
_G = {x['slug']: x for x in json.load(open(R + '/assets/social/holiday-album-grids/spec.json'))}
_g = _G.get(d['slug'], {})
# Dec 1: a non-partner brand (Sunday Mahjong) has no code; never print one (grid spec code 0 = no code)
PILL = f'Code MAHJMATCH at {d["brand"]}' if _g.get('code', 1) else f'Shop {d["brand"]}'
nxt = f'Day {day + 1} tomorrow' if day < 12 else 'Merry Christmas!'
html = f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
body{{margin:0}}.c{{width:1080px;height:1920px;box-sizing:border-box;background:repeating-linear-gradient(45deg,#c8102e 0 22px,#fff 22px 44px);padding:26px}}
.in{{width:100%;height:100%;box-sizing:border-box;background:#f7ede3;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:200px 70px 260px}}
.k{{font:700 30px Bit;letter-spacing:7px;color:#1d6b3f}}h1{{font:150px/0.95 Cap;color:#b3122b;margin:30px 0 10px}}
.s{{font:italic 50px/1.25 PF;color:#5a0d16}}.p{{margin-top:56px;background:#1d6b3f;color:#fff;font:700 46px Bit;padding:22px 46px;border-radius:60px}}
.n{{margin-top:56px;font:64px Cap;color:#1d6b3f}}.fh{{height:120px;margin-top:40px}}</style></head><body><div class="c"><div class="in">
<div class="k">12 TILE SETS OF CHRISTMAS</div><h1>{VERB}<br>ALBUM</h1>
<div class="s">for all {count} {d["name"]} matches<br>and Find Your Mat-ch</div>
<div class="p">{PILL}</div><div class="n">{nxt}</div>
<img class="fh" src="{R}/assets/brand/flame-heart-holiday.png"></div></div></body></html>'''
wd = out + '_work'; os.makedirs(wd, exist_ok=True); open(wd + '/p.html', 'w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto('file://' + wd + '/p.html'); pg.wait_for_timeout(700)
    pg.screenshot(path=out); b.close()
print(out)
