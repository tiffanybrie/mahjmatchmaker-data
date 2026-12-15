"""Launch-row MIDDLE post (Tiffany Dec 8 12:00pm): "there's always going to be a carousel post with a cover card [the dating
profile], and there's going to be a middle post ... some sort of highlight about that set". For Beaumont: a swipe-through
carousel of ALL of the set's Oh My Mahjong matches, current and retired, each shown on the table in Find Your Mat-ch.

Usage: python3 omm_matches_carousel.py beaumont
Reads  assets/social/<key>-launch/fym-table/omm-order.json  (album order) + <key>-omm-<slug>.jpg
Writes assets/social/<key>-launch/middle/1.jpg ... N.jpg (1080x1350)."""
import sys, os, json, html, asyncio, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../tileprofile')
from playwright.async_api import async_playwright
from PIL import Image
from common import css, url, R

key = sys.argv[1]
D = f'{R}assets/social/{key}-launch/fym-table/'
OUT = f'{R}assets/social/{key}-launch/middle/'; os.makedirs(OUT, exist_ok=True)
TMP = f'/home/claude/work-middle-{key}/'; os.makedirs(TMP, exist_ok=True)
SET = {'beaumont': 'Beaumont'}.get(key, key.replace('-', ' ').title())
FIX = {'preppy-soiree': 'Preppy Soirée', 'soho': 'SoHo', 'in-full-bloom-oh-my-mahjong-x-tuckernuck': 'In Full Bloom (x Tuckernuck)'}
e = html.escape
mats = []
for slug, _src in json.load(open(D + 'omm-order.json')):
    ret = slug.endswith('-retired'); base = slug[:-8] if ret else slug
    f = D + f'{key}-omm-{slug}.jpg'
    assert os.path.exists(f), f
    mats.append({'img': f, 'name': FIX.get(base, base.replace('-', ' ').title()), 'ret': ret})
N = len(mats); nret = sum(m['ret'] for m in mats)
PER = 4; pages = math.ceil(N / PER)
TILE = f'{R}assets/tiles/album/{key}.jpg'
BG = """<div style="position:absolute;right:-190px;top:-170px;width:650px;height:650px;border-radius:50%;background:#f9dccf"></div>
<div style="position:absolute;left:-170px;bottom:-200px;width:530px;height:530px;border-radius:50%;background:#efdccd"></div>"""
FOOT = f'<img src="{url("assets/brand/mahjmatchmaker-wordmark-notag.png")}" style="position:absolute;left:50%;transform:translateX(-50%);bottom:44px;width:250px">'

def doc(body):
    return f'<!doctype html><html><head><meta charset=utf8><style>{css(1080, 1350, "#054689")}html,body{{background:#f6e9df}}</style></head><body>{BG}{body}{FOOT}</body></html>'

PHONE = f'{R}assets/social/{key}-launch/fym-phones/raw/omm-lily.png'   # Beaumont on Lily in Find Your Mat-ch, in the phone (her Dec 8 12:42pm: lead with the phone)
sys.path.insert(0, next(os.path.join(d, 'scripts/lib') for d in [os.path.dirname(os.path.abspath(__file__))] * 1 + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * k)) for k in range(1, 5)] if os.path.exists(os.path.join(d, 'scripts/lib/current_assets.py')))); import current_assets as CA  # Dec 15: covers come from registers/current-assets.json only
ALBUM_COVER = CA.cover(key)
CARDS = [f'{R}assets/cards/{key}/{key}-mahjong-tiles-oh-my-mahjong-{m}-mat.jpg' for m in ('hawthorne', 'lily', 'palomino')]
NCARDS = len(json.load(open(f'{R}assets/cards/{key}/manifest.json'))['cards'])
ncur = N - nret

def cover():   # Dec 8 12:42pm (Tiffany): lead with Beaumont on a mat in Find Your Mat-ch ON THE PHONE; say current AND retired loud
    return doc(f"""
<div class="cap" style="position:absolute;left:40px;right:40px;top:60px;text-align:center;font-size:64px;line-height:1.02">{e(SET)}'s Oh My Mahjong<br>mat-ches</div>
<div style="position:absolute;left:0;right:0;top:232px;text-align:center"><span style="display:inline-block;background:#c8325f;color:#fff;border-radius:999px;font:700 34px Bit;letter-spacing:.12em;padding:14px 34px">CURRENT + RETIRED</span></div>
<div class="pf" style="position:absolute;left:0;right:0;top:322px;text-align:center;font-size:34px;color:#3c4f73">{ncur} current + {nret} retired, set on the table in Find <span style="font-weight:600">Your</span> Mat-ch&trade;</div>
<div style="position:absolute;left:285px;top:410px;width:510px;height:1000px;border-radius:72px;background:#111;padding:16px;box-shadow:0 24px 50px rgba(5,40,90,.25)">
 <div style="width:100%;height:100%;border-radius:58px;overflow:hidden;background:#fff url({url(PHONE)}) center 0/100% auto no-repeat;position:relative"><div style="position:absolute;left:50%;top:14px;transform:translateX(-50%);width:150px;height:40px;border-radius:20px;background:#111"></div></div></div>""").replace(FOOT, '')

def cover_old():
    return doc(f"""
<div style="position:absolute;left:0;right:0;top:96px;text-align:center" class="caps">Oh My Mahjong · {e(SET)}</div>
<div class="cap" style="position:absolute;left:60px;right:60px;top:150px;text-align:center;font-size:104px;line-height:1">{e(SET)}'s<br>Oh My Mahjong<br>mat-ches</div>
<div style="position:absolute;left:190px;top:520px;width:700px;height:560px;border-radius:28px;background:url({url(TILE)}) center/cover;box-shadow:0 22px 50px rgba(5,40,90,.18)"></div>
<div class="pf" style="position:absolute;left:0;right:0;top:1120px;text-align:center;font-size:40px;color:#3c4f73">{N} mats, current + retired. Swipe through them all &rarr;</div>""")

def grid(i):
    chunk = mats[i * PER:(i + 1) * PER]
    cells = ''.join(
        f'<div><div style="position:relative;width:440px;height:440px;border-radius:20px;background:url({url(m["img"])}) center/cover;box-shadow:0 10px 26px rgba(6,40,90,.16)">'
        + ('<div style="position:absolute;left:14px;top:14px;background:#fff;border-radius:99px;padding:6px 16px;font:700 18px Bit;letter-spacing:.16em;text-transform:uppercase;color:#c8325f">Retired</div>' if m['ret'] else '')
        + f'</div><div style="margin-top:12px;font:700 28px/1.1 Bit;color:var(--navy);text-align:center">{e(m["name"])}</div></div>' for m in chunk)
    return doc(f"""
<div style="position:absolute;left:0;right:0;top:56px;text-align:center" class="caps">{e(SET)} on Oh My Mahjong · {i * PER + 1}-{i * PER + len(chunk)} of {N}</div>
<div class="pf" style="position:absolute;left:0;right:0;top:94px;text-align:center;font-size:27px;color:#3c4f73">current + retired, in Find <span style="font-weight:600">Your</span> Mat-ch&trade; Table view</div>
<div style="position:absolute;left:70px;right:70px;top:152px;display:grid;grid-template-columns:440px 440px;gap:30px 60px;justify-content:center">{cells}</div>""")

def end():   # Dec 8 12:42pm: tie it together: the album's match cards + Comment MATCH (sends Find Your Mat-ch + the albums) + code
    fan = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:300px;height:375px;transform:rotate({r}deg);border-radius:14px;overflow:hidden;box-shadow:0 14px 30px rgba(5,40,90,.22);background:url({url(f)}) center/cover"></div>'
                  for f, x, y, r in ((CARDS[0], 150, 260, -9), (CARDS[2], 630, 260, 9), (ALBUM_COVER, 380, 220, 0)))
    return doc(f"""
<div class="cap" style="position:absolute;left:60px;right:60px;top:70px;text-align:center;font-size:76px;line-height:1">{e(SET)} is all<br>mat-ched up!</div>
{fan}
<div class="pf" style="position:absolute;left:80px;right:80px;top:690px;text-align:center;font-size:35px;line-height:1.3;color:#3c4f73">See all {NCARDS} match cards in {e(SET)}'s album,<br>or try {e(SET)} on any mat in Find <span style="font-weight:600">Your</span>&nbsp;Mat&#8209;ch&trade;</div>
<div style="position:absolute;left:0;right:0;top:850px;text-align:center"><span style="display:inline-block;background:#c8325f;color:#fff;border-radius:999px;font:700 40px Bit;padding:20px 44px">Comment MATCH</span></div>
<div style="position:absolute;left:0;right:0;top:960px;text-align:center;font:600 28px Bit;color:#3c4f73">for a link to Find Your Mat-ch + {e(SET)}'s album</div>
<div style="position:absolute;left:0;right:0;top:1040px;text-align:center"><span class="pill" style="font-size:28px;padding:14px 30px">Code MAHJMATCH at Oh My Mahjong</span></div>""")

def end_old():
    return doc(f"""
<div class="cap" style="position:absolute;left:70px;right:70px;top:230px;text-align:center;font-size:96px;line-height:1.02">Which one<br>is your<br>mat-ch?</div>
<div class="pf" style="position:absolute;left:110px;right:110px;top:620px;text-align:center;font-size:42px;line-height:1.3;color:#3c4f73">Set {e(SET)} on any of them,<br>or on 1,500+ more mats,<br>in Find <span style="font-weight:600">Your</span> Mat-ch&trade;<br>at mahjmatchmaker.com</div>
<div style="position:absolute;left:0;right:0;top:900px;text-align:center"><span class="pill">Code MAHJMATCH at Oh My Mahjong</span></div>""")

async def main():
    slides = [cover()] + [grid(i) for i in range(pages)] + [end()]
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        for n, h in enumerate(slides, 1):
            hp = f'{TMP}s{n}.html'; open(hp, 'w').write(h)
            await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
            png = f'{TMP}s{n}@2x.png'; await pg.screenshot(path=png)
            Image.open(png).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(f'{OUT}{n}.jpg', quality=93)
        await b.close()
    print(OUT, len(slides), 'slides;', N, 'mats,', nret, 'retired')
asyncio.run(main())
