"""12 Tile Sets of Christmas series card (Tiffany Dec 1 12:45pm: "something branded that looks like 12 Christmas tiles... that we'll
reuse every day... more substantial"). An advent calendar of 12 mahjong tiles (3 x 4, the same 4 rows of 3 the grid will have):
days already shown are turned over to their album cover, today's tile is lit and labelled, later days show their number.
Usage: advent.py <day> <out.png> [WxH]   (default 1080x1920 story/reel; 1080x1350 for a feed slide). Order: config/social/12-days.json"""
import json, sys, os, base64
from playwright.sync_api import sync_playwright
R = '/home/claude/mahjmatchmaker-data'; F = R + '/scripts/social/tileprofile/fonts'
CLOSED = '--closed' in sys.argv; sys.argv = [a for a in sys.argv if a != '--closed']
day = int(sys.argv[1]); out = os.path.abspath(sys.argv[2]); W, H = map(int, (sys.argv[3] if len(sys.argv) > 3 else '1080x1920').split('x'))
S = json.load(open(R + '/config/social/12-days.json'))['days']
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode(open(R + '/' + p, 'rb').read()).decode()
tall = H > 1500; tw = 200 if tall else 150; th = int(tw * 1.32)
tiles = ''
for i, d in enumerate(S, 1):
    cls = 'on' if i == day else ('done' if i < day else 'later')
    face = (f'<img src="{b64(d["cover"])}">' if (i < day or (i == day and not CLOSED)) and d.get('cover') else f'<span class="num">{i}</span>')
    lab = f'<div class="today">DAY {i}</div>' if i == day else ''
    tiles += f'<div class="t {cls}" style="width:{tw}px;height:{th}px"><div class="face">{face}</div>{lab}</div>'
d = S[day - 1]
html = f'''<html><head><meta charset="utf-8"><style>@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
body{{margin:0}}.c{{width:{W}px;height:{H}px;box-sizing:border-box;background:repeating-linear-gradient(45deg,#c8102e 0 22px,#fff 22px 44px);padding:26px}}
.in{{width:100%;height:100%;box-sizing:border-box;background:#f7ede3;border-radius:20px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:{'150px 40px 170px' if tall else '20px 40px'}}}
.k{{font:700 30px Bit;letter-spacing:7px;color:#1d6b3f}}
h1{{font:{'106' if tall else '82'}px/0.95 Cap;color:#b3122b;margin:10px 0 0;text-align:center}}h1 span{{color:#1d6b3f}}
.g{{display:grid;grid-template-columns:repeat(3,{tw}px);gap:{'26px 30px' if tall else '18px 26px'};margin:{'34px 0 34px' if tall else '18px 0 18px'}}}
.t{{position:relative;border-radius:18px;background:#1d6b3f;padding:0 0 12px 0;box-sizing:border-box;box-shadow:0 8px 16px rgba(60,20,20,.22)}}
.face{{width:100%;height:100%;background:#fffaf2;border-radius:16px;overflow:hidden;display:flex;align-items:center;justify-content:center;border:3px solid #e9dccb;box-sizing:border-box}}
.face img{{width:100%;height:100%;object-fit:cover}}.num{{font:{'84' if tall else '64'}px Cap;color:#b3122b}}
.later .num{{color:#c9a8a0}}.on{{outline:8px solid #e8b931;outline-offset:6px}}
.today{{position:absolute;left:50%;bottom:-24px;transform:translateX(-50%);background:#e8b931;color:#5a0d16;font:700 26px Bit;letter-spacing:3px;padding:6px 18px;border-radius:30px;white-space:nowrap}}
.d{{font:{'56' if tall else '46'}px/1.05 Cap;color:#1d6b3f;text-align:center;margin-top:10px}}.b{{font:italic {'36' if tall else '30'}px PF;color:#5a0d16;margin-top:6px}}
.wm{{height:{'50' if tall else '40'}px;margin-top:{'26' if tall else '14'}px}}</style></head><body><div class="c"><div class="in">
<div class="k">MAHJ MATCHMAKER PRESENTS</div><h1>12 Tile Sets<br><span>of Christmas</span></h1>
<div class="g">{tiles}</div>
<div class="d">Day {day}: {d["name"]}</div><div class="b">by {d["brand"]}</div>
<img class="wm" src="{R}/assets/brand/mahjmatchmaker-wordmark-holiday-notag.png"></div></div></body></html>'''
wd = out + '_work'; os.makedirs(wd, exist_ok=True); open(wd + '/p.html', 'w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H}); pg.goto('file://' + wd + '/p.html'); pg.wait_for_timeout(800)
    ov = pg.evaluate("(()=>{const i=document.querySelector('.in').getBoundingClientRect(),k=document.querySelector('.k').getBoundingClientRect(),w=document.querySelector('.wm').getBoundingClientRect();return k.top<i.top+10||w.bottom>i.bottom-10})()")
    assert not ov, 'content overflows the card'
    pg.screenshot(path=out); b.close()
print(out)
