"""'Her top 3, set on the table' static (Dec 1 2026: the middle grid post must vary album to album; Tiffany 12:32pm).
#1 big, #2 and #3 below, each a real Find Your Mat-ch Table view crop (tiles, mat, racks on the table).
Usage: build.py <spec.json> <out.jpg>  spec {name, brand, count, code, items:[{img, mat, by}] x3}  img = 1080x1920 hook frame"""
import json, sys, os
from PIL import Image
from playwright.sync_api import sync_playwright
R = '/home/claude/mahjmatchmaker-data'; F = R + '/scripts/social/tileprofile/fonts'
sp = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2]); W = out + '_work'; os.makedirs(W, exist_ok=True)
for i, it in enumerate(sp['items']):
    Image.open(R + '/' + it['img']).convert('RGB').crop(tuple(sp.get('box', [120, 580, 964, 1424]))).save(f'{W}/t{i}.jpg', quality=93)
def card(i, it, sz):
    return (f'<div class="k" style="width:{sz}px"><div class="n">{i+1}</div><img src="t{i}.jpg" style="width:{sz}px;height:{sz}px">'
            f'<div class="l"><b>{it["mat"]}</b><br>{it["by"]}</div></div>')
I = sp['items']; G4 = len(I) == 4  # Dec 1: 2x2 'top 4 on the table' variant (Lagoon) so no two albums share a middle-post format
html = f'''<html><head><style>@font-face{{font-family:Cap;src:url({F}/Caprasimo.ttf)}}
@font-face{{font-family:PF;font-style:italic;src:url({F}/playfair-display-latin-400-italic.woff2)}}
@font-face{{font-family:Bit;font-weight:700;src:url({F}/bitter-latin-700-normal.woff2)}}
@font-face{{font-family:Bit;font-weight:600;src:url({F}/bitter-latin-600-normal.woff2)}}
body{{margin:0}}.c{{width:1080px;height:1350px;background:#f6e9df;display:flex;flex-direction:column;align-items:center;box-sizing:border-box;padding:46px 40px 34px}}
h1{{font:88px/1 Cap;color:#054689;margin:0 0 8px}}.b{{font:700 26px Bit;letter-spacing:5px;color:#c8325f}}.s{{font:italic 32px PF;color:#062a55;margin:6px 0 20px}}
.s i{{font-style:italic}}.k{{position:relative;text-align:center}}.k img{{border-radius:18px;display:block;box-shadow:0 6px 18px rgba(6,42,85,.18)}}
.n{{position:absolute;top:-14px;left:-14px;width:58px;height:58px;border-radius:50%;background:#c8325f;color:#fff;font:700 30px/58px Bit;z-index:2}}
.l{{font:600 22px Bit;color:#062a55;margin-top:8px;line-height:1.25}}.row{{display:flex;gap:40px;margin-top:20px}}
.f{{margin-top:auto;text-align:center}}.p{{display:inline-block;background:#c8325f;color:#fff;font:700 26px Bit;padding:12px 28px;border-radius:40px}}
.code{{font:600 23px Bit;color:#062a55;margin-top:10px}}</style></head><body><div class="c">
<h1>{sp["name"]}</h1><div class="b">BY {sp["brand"].upper()}</div><div class="s">Her top {len(I)}, set on the table in Find Your Mat-ch</div>
{(('<div class="row">'+card(0, I[0], 420)+card(1, I[1], 420)+'</div><div class="row">'+card(2, I[2], 420)+card(3, I[3], 420)+'</div>') if G4 else (card(0, I[0], 520)+'<div class="row">'+card(1, I[1], 310)+card(2, I[2], 310)+'</div>'))}
<div class="f"><div class="p">Comment ALBUM to see all {sp["count"]}</div><div class="code">Code MAHJMATCH at {sp["brand"]}</div></div></div></body></html>'''
open(f'{W}/p.html', 'w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    pg.goto('file://' + W + '/p.html'); pg.wait_for_timeout(700)
    assert pg.evaluate("document.querySelector('.c').scrollHeight") <= 1350, 'overflows'
    pg.screenshot(path=out, type='jpeg', quality=90); b.close()
print(out)
