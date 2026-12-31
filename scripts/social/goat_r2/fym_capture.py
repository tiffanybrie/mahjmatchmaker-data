#!/usr/bin/env python3
"""Year of the Goat, ROUND 2: capture the REAL Find Your Mat-ch (live, 1.25.18) with the Goat tiles on Oh My Mahjong mats.
Drives the public page headless with real pointer clicks: opens ?set=year-of-the-goat, turns on "Same brand as my tiles"
(Oh My Mahjong mats only), then taps heart / X and screenshots the app after each swipe at 3x (1170x2532). Shot i shows the
mat named in assets.py FYM[i]. The last step opens "Shop + make my match card" (card0.png). Nothing is saved or changed in the app.
Out: /home/claude/goat4/fym/shots/ (scratch; assets.py copies what the kit uses into assets/social/year-of-the-goat-launch/r2/fym/).
The app's own match cards (card-goat etc.) were saved the same way: tap "Shop + make my match card" on the wanted mat and read the
card image the app draws (2160x3840)."""
import json,sys
from playwright.sync_api import sync_playwright
OUT='/home/claude/goat4/fym/shots/'
SEQ=['yes','yes','no','yes','yes','yes','no','yes','yes','yes','no','yes']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=3)
    pg=ctx.new_page(); pg.goto('https://www.mahjmatchmaker.com/find-your-match?set=year-of-the-goat',timeout=90000); pg.wait_for_timeout(11000)
    pg.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits
    f=pg.frames[1]
    sy=f.evaluate("()=>[window.scrollY,document.scrollingElement.scrollTop]"); print('scroll',sy)
    try: f.locator('button:visible,a:visible').filter(has_text='No thanks').first.click(timeout=1500)
    except Exception as ex: print('no popup')
    f.locator('button.sameb').first.click(); pg.wait_for_timeout(3000)
    def fix(): f.evaluate("()=>{const s=[...document.querySelectorAll('.deck')].filter(x=>x.offsetParent)[0];const r=s.getBoundingClientRect();window.scrollBy(0,r.top-52)}"); pg.wait_for_timeout(500)
    fix(); pg.evaluate("()=>window.scrollTo(0,0)"); pg.wait_for_timeout(1000)
    def name(): return f.evaluate("()=>{const s=[...document.querySelectorAll('.scard')].filter(x=>x.offsetParent)[0];return s?s.innerText.replace(/\\n+/g,' | ').slice(0,90):''}")
    print(f.evaluate("()=>{const s=[...document.querySelectorAll('.scard')].filter(x=>x.offsetParent)[0];const r=s.getBoundingClientRect();const p=s.querySelector('.ph').getBoundingClientRect();return [r.left,r.top,r.width,r.height,p.left,p.top,p.width,p.height]}"))
    meta=[{'i':0,'name':name()}]; pg.screenshot(path=OUT+'s00.png')
    for i,k in enumerate(SEQ,1):
        f.locator(f'button.r2yn.{k}:visible').first.click(timeout=5000); pg.wait_for_timeout(1700); fix()
        pg.screenshot(path=OUT+f's{i:02d}.png'); meta.append({'i':i,'did':k,'name':name()})
    json.dump(meta,open(OUT+'meta.json','w'),indent=1); print(json.dumps(meta))
    f.locator('button.r2make:visible').first.click(timeout=5000); pg.wait_for_timeout(7000)
    print(f.evaluate("()=>[...document.querySelectorAll('img,canvas')].filter(x=>x.offsetParent&&x.getBoundingClientRect().width>200).map(x=>[x.tagName,x.className,x.id,Math.round(x.getBoundingClientRect().top),Math.round(x.getBoundingClientRect().width),Math.round(x.getBoundingClientRect().height),(x.src||'').slice(0,60),x.naturalWidth||x.width])"))
    print(f.evaluate("()=>document.body.innerText.slice(document.body.innerText.indexOf('Your match card'),document.body.innerText.indexOf('Your match card')+900)"))
    pg.screenshot(path=OUT+'card0.png')
    b.close()
