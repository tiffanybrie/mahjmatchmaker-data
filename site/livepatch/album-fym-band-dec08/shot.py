import sys
from playwright.sync_api import sync_playwright
add=open('sections.html').read()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,n,scale in [(390,'phone',2),(1200,'desktop',1)]:
        pg=b.new_page(viewport={'width':w,'height':900},device_scale_factor=scale)
        pg.goto('https://www.mahjmatchmaker.com/beaumont-mahjong-tile-matches',wait_until='domcontentloaded',timeout=60000); pg.wait_for_timeout(4000)
        pg.evaluate("h=>{var t=document.getElementById('top-omm-matches');var d=document.createElement('div');d.innerHTML=h;while(d.firstChild)t.parentNode.insertBefore(d.firstChild,t);}",add)
        pg.evaluate("document.querySelectorAll('.mmx-sl img,.mmx-stage img').forEach(i=>i.loading='eager')")
        for sel in ('.mm3-guides','.mmx-prof','#find-your-match','#top-omm-matches'):
            pg.evaluate(f"document.querySelector('{sel}').scrollIntoView()"); pg.wait_for_timeout(1500)
        print(n,'width',pg.evaluate("document.documentElement.scrollWidth"), pg.evaluate("[...document.querySelectorAll('.mmx-stage img')].map(i=>i.naturalWidth)"))
        y0=pg.evaluate("document.querySelector('.mm3-guides').getBoundingClientRect().top+scrollY")
        y1=pg.evaluate("document.querySelector('#top-omm-matches').getBoundingClientRect().top+scrollY")+(560 if w<500 else 440)
        pg.screenshot(path=f'beaumont-mock-{n}.png',full_page=True,clip={'x':0,'y':y0,'width':w,'height':y1-y0})
        f0=pg.evaluate("document.querySelector('#find-your-match').getBoundingClientRect().top+scrollY"); f1=pg.evaluate("document.querySelector('#find-your-match').getBoundingClientRect().bottom+scrollY")
        pg.screenshot(path=f'/tmp/band-{n}.png',full_page=True,clip={'x':0,'y':f0-20,'width':w,'height':f1-f0+40})
    b.close()
