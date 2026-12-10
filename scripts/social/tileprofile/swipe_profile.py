"""Tile Set Profile, version D = THE STANDARD (Tiffany approved Oct 19, 11:19pm): no LIKE stamp, launch day line, 3 prompts (looking for / love language / irrational fear), no color row.
Based on version C: dating-app profile (Oct 19).
Tiffany asked for a version built from the swipe-app trademarks: photo dashes, LIKE stamp, name + verified check,
green active dot, interest pills, "Looking for", a prompt, basics row and the 5-button row.
Oct 21 (Tiffany, carousel work): the profile UI uses ONLY an X and a heart, like Find Your Match and the posted intro
carousel (intro_framed.py). No rewind, star or lightning bolt, and no crush/nope/pass wording. BUTTONS below is the one
place the row is defined; intro_framed.py and every story/feed/reel use of this card read it.
Oct 21 1:47pm: the round up-arrow 'info' button on the photo is gone too, so no circle button but X + heart appears.
Usage: python3 scripts/social/tileprofile/swipe_profile.py   (writes assets/colorcards/papaya-spritz/00-papaya-spritz-mahjong-tiles-profile-c-story.jpg)
Labels stay level (doc 79 label rule, max 12 deg). The LIKE stamp is the one tilted element at -12.
"""
import os, asyncio
from PIL import Image
from playwright.async_api import async_playwright

R = '/home/claude/mahjmatchmaker-data'
F = f'file://{R}/scripts/social/tileprofile/fonts'
u = lambda p: f'file://{R}/{p}'
OUT = f'{R}/assets/colorcards/papaya-spritz/00-papaya-spritz-mahjong-tiles-profile-d-story.jpg'
TMP = os.path.dirname(os.path.abspath(__file__)) + '/html'
os.makedirs(TMP, exist_ok=True)

P = dict(name='Papaya Spritz', brand='Oh My Mahjong', photo='assets/tiles/album/papaya-spritz.jpg',
         active='Launching Wed 10/21', looking='A mat that can keep up at happy hour',
         pills=['Prosecco', 'Golden hour', 'Pink mats', 'Patio season'],
         love='Bubbles and scalloped edges',
         prompt_q='My most irrational fear', prompt_a='Being the designated driver.',
         basics=[('#de7e30', 'Papaya backs'), ('#a8a3e1', 'Lavender layer'), ('#c8d7a5', 'Light lime layer'), ('#ef7aa0', 'Pink faces')],
         matches=50)

# Nov 6 (Juniper): any other set -> python3 swipe_profile.py <key>, fields from config/profiles/<key>.json 'swipe'.
# Papaya (no argument, or 'papaya-spritz') is unchanged.
import sys, json
KEY = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else 'papaya-spritz'
if KEY != 'papaya-spritz':
    _p = json.load(open(f'{R}/config/profiles/{KEY}.json')); _c = json.load(open(f'{R}/config/colorcards.json'))['sets'][KEY]
    _w = _p['swipe']
    P = dict(name=_p['name'], brand=_p['brand'], photo=_w.get('photo', _c['tile']), active=_p['launch_line'].split(' · ')[0],
             looking=_w['looking'], pills=_w['pills'], love=_w['love'], prompt_q=_w['prompt_q'], prompt_a=_w['prompt_a'],
             basics=[], matches=_p['matches'], boxes=_w.get('boxes'), personality=_w.get('personality'), whose=_p.get('whose'),
             photo_h=_w.get('photo_h', 850))  # Dec 10 (Goat): three 2-line answers need a shorter photo so the boxes clear the X/heart row on the framed slide
    OUT = f'{R}/assets/colorcards/{KEY}/00-{KEY}-mahjong-tiles-profile-d-story.jpg'

def svg(path, color, size, stroke=6, fill='none'):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 48 48"><path d="{path}" fill="{fill}" stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round"/></svg>'

HEART = 'M24 40 C10 30 6 23 6 17 C6 11 11 7 16 7 C20 7 22 9 24 12 C26 9 28 7 32 7 C37 7 42 11 42 17 C42 23 38 30 24 40 Z'
X = 'M14 14 L34 34 M34 14 L14 34'

def btn(d, color, size, inner, fill='none', stroke=5, bg='#fff'):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;'
            f'box-shadow:0 10px 24px rgba(5,40,90,.16),0 2px 6px rgba(5,40,90,.10)">{svg(d, color, inner, stroke, fill)}</div>')

def buttons(size, inner_x, inner_h):
    """The ONLY profile button row: X (navy on white) + heart (white on flame), same size. Oct 21 rule."""
    return btn(X, '#054689', size, inner_x, stroke=6) + btn(HEART, '#fff', size, inner_h, fill='#fff', stroke=2, bg='#f56c8c')

_bx = P.get('boxes') or [['Looking for', P['looking']], ['Love language', P['love']], [P['prompt_q'], P['prompt_a']]]
BOXES = ''.join(f'<div class="box"><div class="q">{(svg(HEART, "#c8325f", 30, 4, "#f56c8c") + " ") if i == 0 else ""}{q}</div><div class="a{" wr" if len(a) > 38 else ""}">{a}</div></div>' for i, (q, a) in enumerate(_bx))
pills = ''.join(f'<span class="pill">{t}</span>' for t in P['pills'])  # Oct 20: Tinder labels these "Interests"
PIN = 'M24 44 C24 44 10 29 10 19 C10 11 16 5 24 5 C32 5 38 11 38 19 C38 29 24 44 24 44 Z M24 24 A5 5 0 1 0 24 14 A5 5 0 1 0 24 24 Z'
basics = ''.join(f'<span class="basic"><span class="dot" style="background:{c}"></span>{t}</span>' for c, t in P['basics'])

HTML = f"""<!doctype html><html><head><meta charset=utf8><style>
@font-face{{font-family:Capra;src:url('{F}/Caprasimo.ttf')}}
@font-face{{font-family:Hand;src:url('{F}/Caveat-Bold.ttf')}}
@font-face{{font-family:PF;font-style:italic;font-weight:400;src:url('{F}/playfair-display-latin-400-italic.woff2')}}
@font-face{{font-family:Bit;font-weight:400;src:url('{F}/bitter-latin-400-normal.woff2')}}
@font-face{{font-family:Bit;font-weight:600;src:url('{F}/bitter-latin-600-normal.woff2')}}
@font-face{{font-family:Bit;font-weight:700;src:url('{F}/bitter-latin-700-normal.woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--navy:#054689;--flame:#f56c8c;--rose:#c8325f;--cream:#f6e9df}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--cream);color:var(--navy);font-family:Bit,Georgia,serif}}
.abs{{position:absolute}}
.card{{position:absolute;left:60px;top:170px;width:960px;height:1500px;background:#fff;border-radius:44px;overflow:hidden;
  box-shadow:0 30px 70px rgba(5,40,90,.20),0 4px 12px rgba(5,40,90,.10)}}
._ph{{}}.photo{{position:absolute;left:0;top:0;width:960px;height:{P.get('photo_h', 850)}px;background:url('{u(P['photo'])}') center/cover}}
.bars{{position:absolute;left:24px;right:24px;top:22px;display:flex;gap:10px}}
.bars i{{flex:1;height:8px;border-radius:4px;background:rgba(255,255,255,.5)}}
.bars i:first-child{{background:#fff}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:500px;background:linear-gradient(to bottom,rgba(40,14,4,0),rgba(40,14,4,.82))}}
.name{{position:absolute;left:44px;bottom:226px;font-family:Capra;font-size:96px;color:#fff;line-height:1;display:flex;align-items:center;gap:20px}}
.check{{width:62px;height:62px;border-radius:50%;background:#3d8fe0;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 5px #fff}}
.meta{{position:absolute;left:46px;bottom:178px;font:600 34px Bit;color:#fff;display:flex;align-items:center;gap:14px}}
.meta .g{{width:20px;height:20px;border-radius:50%;background:#5fd36b;box-shadow:0 0 0 4px rgba(95,211,107,.35)}}
.meta .b{{font-weight:400;opacity:.9}}
.loc{{position:absolute;left:44px;bottom:130px;font:400 32px Bit;color:#fff;display:flex;align-items:center;gap:12px;opacity:.95}}
.info{{position:absolute;right:40px;bottom:96px;width:66px;height:66px;border-radius:50%;border:4px solid #fff;display:flex;align-items:center;justify-content:center}}
.pillrow{{position:absolute;left:44px;right:44px;bottom:24px;display:flex;gap:10px;flex-wrap:nowrap;align-items:center}}
.ilab{{position:absolute;left:44px;bottom:80px;font:600 32px Bit;color:#fff;display:flex;align-items:center;gap:12px}}
.pill{{font:600 23px Bit;color:#fff;border:2.5px solid rgba(255,255,255,.85);border-radius:999px;padding:8px 20px;white-space:nowrap;background:rgba(255,255,255,.12)}}
.stamp{{position:absolute;left:64px;top:110px;transform:rotate(-12deg);border:9px solid #3fae5a;color:#3fae5a;font:700 104px Bit;letter-spacing:.06em;
  padding:0 26px;border-radius:18px;background:rgba(255,255,255,.80)}}
.body{{position:absolute;left:44px;right:44px;top:{P.get('photo_h', 850) + 34}px}}
.box{{background:#fdf4ee;border-radius:26px;padding:22px 30px;margin-bottom:20px}}
.q{{font:700 22px Bit;letter-spacing:.2em;text-transform:uppercase;color:var(--rose);margin-bottom:8px;display:flex;align-items:center;gap:12px}}
.a{{font-family:Capra;font-size:43px;line-height:1.08;color:var(--navy);white-space:nowrap}}.a.wr{{white-space:normal;font-size:36px;text-wrap:balance}}
.pa{{font-family:Capra;font-size:43px;line-height:1.05;color:var(--navy);white-space:nowrap}}/* Nov 24 (Tiffany): the third answer matches the other two, no italic */
.basics{{display:flex;flex-wrap:nowrap;gap:9px}}
.basic{{display:inline-flex;align-items:center;gap:10px;font:600 23px Bit;color:var(--navy);background:#fff;border:2.5px solid #ecdcd0;border-radius:999px;padding:8px 16px 8px 10px}}
.dot{{width:26px;height:26px;border-radius:50%;box-shadow:0 0 0 3px #fff,0 1px 4px rgba(5,40,90,.2)}}
.btns{{position:absolute;left:0;right:0;top:1615px;display:flex;justify-content:center;align-items:center;gap:140px}}
.foot{{position:absolute;left:0;right:0;top:1810px;text-align:center;font:700 26px Bit;letter-spacing:.12em;text-transform:uppercase;color:var(--navy)}}
.foot b{{color:var(--rose)}}
</style></head><body><div style="position:relative;width:1080px;height:1920px;overflow:hidden">
<div class="abs" style="right:-220px;top:-200px;width:760px;height:760px;border-radius:50%;background:#f9dccf"></div>
<div class="abs" style="left:-200px;bottom:-240px;width:620px;height:620px;border-radius:50%;background:#efdccd"></div>
<img class="abs" src="{u('assets/brand/mahjmatchmaker-wordmark-notag.png')}" style="left:50%;transform:translateX(-50%);top:58px;width:430px">
<div class="card">
 <div class="photo">
 <div class="bars">{"<i></i>" * 7}</div>
 <div class="shade"></div>
 <div class="name">{P['name']}<span class="check">{svg('M13 25 L21 33 L36 16', '#fff', 40, 6)}</span></div>
 <div class="meta"><span class="g"></span>{P.get('personality') or P['active']}</div>
 <div class="loc">{svg(PIN, '#fff', 34, 0, '#fff')}Lives at {P['brand']}</div>
 <!-- Oct 21 1:47pm (Tiffany): no info/up-arrow circle on the photo; the only buttons are X + heart -->
 <div class="ilab">{'<svg width="34" height="34" viewBox="0 0 48 48"><rect x="4" y="4" width="17" height="17" rx="4" fill="#fff"/><circle cx="35.5" cy="12.5" r="8.5" fill="#fff"/><path d="M12.5 27 L21 43 H4 Z" fill="#fff"/><path d="M35.5 44 C27 37 26 33 26 30.5 C26 27.5 28.5 26 30.5 26 C32.5 26 34 27 35.5 29 C37 27 38.5 26 40.5 26 C42.5 26 45 27.5 45 30.5 C45 33 44 37 35.5 44 Z" fill="#fff"/></svg>'}Interests</div>
 <div class="pillrow">{pills}</div>
 </div>
 <div class="body">
{BOXES}
 </div>
</div>
<div class="btns">{buttons(130, 58, 62)}</div>
<div class="foot">See all <b>{P['matches']}</b> of {P.get('whose') or 'her'} matches · mahjmatchmaker.com</div>
</div></body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=2)
        hp = f'{TMP}/profile-d.html'; open(hp, 'w').write(HTML)
        await pg.goto('file://' + hp); await pg.wait_for_load_state('networkidle'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate("document.querySelectorAll('.a').forEach(e=>{let s=43;while(e.scrollWidth>e.clientWidth&&s>30){s--;e.style.fontSize=s+'px'}})")
        png = f'{TMP}/profile-d@2x.png'; await pg.screenshot(path=png)
        await pg.locator('.card').screenshot(path=OUT.replace('-story.jpg', '-card@2x.png')); await b.close()
    im = Image.open(png).convert('RGB').resize((1080, 1920), Image.LANCZOS); im.save(OUT, quality=93, optimize=True)
    im.save(OUT.replace('profile-d-story', 'profile-c-story'), quality=93, optimize=True)  # same file under the old name other scripts use

if __name__ == '__main__':
    asyncio.run(main()); print(OUT)
