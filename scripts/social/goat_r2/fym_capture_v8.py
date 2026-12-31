#!/usr/bin/env python3
"""v8: real live Find Your Mat-ch captures at 3x of ONE pairing (Oh My Mahjong Goat set + mat) in its three views: Table, Up close, Aerial.
Out: assets/social/year-of-the-goat-launch/r2/fym8/view-{table,close,aerial}.jpg"""
import os
from PIL import Image
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
OUT = R + 'assets/social/year-of-the-goat-launch/r2/fym8/'; os.makedirs(OUT, exist_ok=True); TMP = '/tmp/g8/'
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox']); ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3)
    pg = ctx.new_page(); pg.goto('https://www.mahjmatchmaker.com/find-your-match?set=year-of-the-goat', timeout=90000); pg.wait_for_timeout(10000)
    pg.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
    f = pg.frames[1]
    try: f.locator('button:visible,a:visible').filter(has_text='No thanks').first.click(timeout=1500)
    except Exception: pass
    f.locator('button.sameb').first.click(); pg.wait_for_timeout(2500)
    for m in ('table', 'close', 'aerial'):
        f.locator(f'button[data-mode={m}]:visible').first.click(timeout=5000); pg.wait_for_timeout(4500)
        pg.evaluate("()=>window.scrollTo(0,0)"); pg.wait_for_timeout(1500)
        if m == 'close':   # the app shows the tile photo above the card in this view: scroll so the card sits right under the sticky header
            f.evaluate("()=>{const s=[...document.querySelectorAll('.deck')].filter(x=>x.offsetParent)[0];const r=s.getBoundingClientRect();window.scrollBy(0,r.top-36)}"); pg.wait_for_timeout(900)
        f.evaluate("()=>{window.__h=[...document.querySelectorAll('*')].filter(e=>e.children.length<4&&e.innerText&&/^Swipe right/.test(e.innerText.trim())&&e.innerText.length<80&&e.offsetParent);window.__h.forEach(e=>{let n=e;if(n.parentElement&&n.parentElement.innerText.length<80)n=n.parentElement;n.style.visibility='hidden';n.dataset.hid=1})}"); pg.wait_for_timeout(200)
        pg.screenshot(path=TMP + m + '.png'); f.evaluate("()=>document.querySelectorAll('[data-hid]').forEach(n=>n.style.visibility='')"); Image.open(TMP + m + '.png').convert('RGB').save(OUT + f'view-{m}.jpg', quality=88)
    b.close()
