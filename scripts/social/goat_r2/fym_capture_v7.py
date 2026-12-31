#!/usr/bin/env python3
"""Year of the Goat, v7 (Tiffany Dec 11, Round 5 + FYM 1.25.20 live, which lets 18.5-inch racks be picked with a fit note): re-capture the REAL Find Your Mat-ch (live) for every phone visual.
Her two rules: (1) the phone only shows mats that are IN her album, her top Oh My Mahjong picks (Heron was taken out: never shown);
(2) racks CONTRAST with the mat instead of tone-matching its edge (Chantilly with purple racks, not blue). The Goat mat keeps its lilac
racks: that pairing is her own pick. Each screen is made the way a visitor would: open ?set=year-of-the-goat, open the Mat picker and
choose the mat by name, open the Racks picker and choose the rack by name, close the picker, screenshot at 3x (1170x2532).
Only the screens Oh My Mahjong racks change are captured (Anastasia + OMM Pink Quartz, Jade + OMM Hot Pink); the other three stay from fym3.
Nothing is saved or changed in the app. Out: assets/social/year-of-the-goat-launch/r2/fym7/screen-N.jpg + meta.json
Usage: python3 scripts/social/goat_r2/fym_capture_r3.py"""
import json, os
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
OUT = R + 'assets/social/year-of-the-goat-launch/r2/fym7/'; os.makedirs(OUT, exist_ok=True); TMP = os.environ.get('GOAT_FYM_TMP', '/tmp/goat-fym7/'); os.makedirs(TMP, exist_ok=True)
# (mat in her album, rack that contrasts with it; None = keep what the app shows = her own lilac pick for the Goat mat)
PAIRS = [('Anastasia', 'Oh My Mahjong Pink Quartz'), ('Jade', 'Oh My Mahjong Hot Pink')]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox']); ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3)
    pg = ctx.new_page(); pg.goto('https://www.mahjmatchmaker.com/find-your-match?set=year-of-the-goat', timeout=90000); pg.wait_for_timeout(10000)
    pg.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
    f = pg.frames[1]
    try: f.locator('button:visible,a:visible').filter(has_text='No thanks').first.click(timeout=1500)
    except Exception: pass
    f.locator('button.sameb').first.click(); pg.wait_for_timeout(2500)
    def pick(tab, q):
        f.locator(f'button.r2b[data-r2open={tab}]').first.click(timeout=5000); pg.wait_for_timeout(1200)
        f.locator(f'[data-tvtab={tab}]').first.click(timeout=5000); pg.wait_for_timeout(600)
        f.locator('#tvq').fill(q); pg.wait_for_timeout(1800)
        its = f.evaluate("()=>[...document.querySelectorAll('#tvpanel button.tvit')].filter(x=>x.offsetParent).map(x=>[x.dataset.tvi,x.className,x.innerText.split('\\n').map(t=>t.trim()).filter(t=>t&&!/in . check fit/.test(t))[0]])")
        hit = [i for i in its if i[2].replace(' Sold out', '') == q and 'off' not in i[1].split()] or [i for i in its if i[2].startswith(q) and 'off' not in i[1].split()]
        assert hit, (q, its[:8])
        f.locator(f'#tvpanel button.tvit[data-tvi="{hit[0][0]}"]').first.click(timeout=5000); pg.wait_for_timeout(1500)
        if f.locator('[data-tvclose]:visible').count(): f.locator('[data-tvclose]:visible').first.click(); pg.wait_for_timeout(900)
        return hit[0][2]
    def fix():
        f.evaluate("()=>{const s=[...document.querySelectorAll('.deck')].filter(x=>x.offsetParent)[0];const r=s.getBoundingClientRect();window.scrollBy(0,r.top-52)}"); pg.wait_for_timeout(400)
        pg.evaluate("()=>window.scrollTo(0,0)"); pg.wait_for_timeout(700)
    name = lambda: f.evaluate("()=>{const s=[...document.querySelectorAll('.scard')].filter(x=>x.offsetParent)[0];return s?s.innerText.replace(/\\n+/g,' | ').slice(0,60):''}")
    meta = []
    for i, (m, rk) in enumerate(PAIRS):
        got_m = pick('mat', m); got_r = pick('racks', rk) if rk else '(app default: her lilac pick)'
        fix(); pg.wait_for_timeout(1200); pg.screenshot(path=TMP + f's{i}.png')
        Image.open(TMP + f's{i}.png').convert('RGB').save(OUT + f'screen-{i}.jpg', quality=86)
        meta.append({'i': i, 'mat': m, 'racks': rk or 'My Fair Mahjong Macaron Purple (her pick for the Goat mat)', 'picked_mat': got_m, 'picked_rack': got_r, 'img': f'fym7/screen-{i}.jpg'}); print(meta[-1])
    ver = f.evaluate("()=>(document.body.innerText.match(/Find Your Mat-ch (\\d+\\.\\d+\\.\\d+)/)||[])[1]")
    json.dump({'app_version': ver, 'screens': meta}, open(OUT + 'meta.json', 'w'), indent=1); b.close()
print('ok', ver)
