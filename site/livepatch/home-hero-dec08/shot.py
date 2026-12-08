from playwright.sync_api import sync_playwright
add=open('hero.html').read()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,n,sc in [(1280,860,'desktop',1),(390,844,'phone',2)]:
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc); pg.goto('https://www.mahjmatchmaker.com/',wait_until='commit',timeout=90000); pg.wait_for_timeout(5000)
        pg.evaluate("""h=>{var h1=document.querySelector('h1');var sec=h1.closest('.page-section');var fe=sec.querySelector('.fluid-engine');var d=document.createElement('div');d.innerHTML=h;fe.parentNode.insertBefore(d,fe);fe.style.display='none';var sb=sec.querySelector('.section-background, .section-border');if(sb)sb.style.display='none';sec.style.background='radial-gradient(circle at 78% 55%,#fbe1e8 0,#fbe1e8 38%,transparent 38.2%),radial-gradient(circle at 0% 110%,#fbe1e8 0,#fbe1e8 16%,transparent 16.2%),#fbf3ea';sec.querySelectorAll('.section-background img, .section-border img').forEach(i=>i.style.display='none');[...sec.querySelectorAll('img')].forEach(i=>{if(!i.closest('.mmh'))i.style.display='none'});
          document.querySelectorAll('header a').forEach(a=>{if(a.textContent.trim()==='Mahjong Matches')a.textContent='Match Albums'});}""",add)
        pg.evaluate("[...document.querySelectorAll('img,[style*=background-image]')].forEach(i=>{if(!i.closest('.mmh')&&!i.closest('header')){var r=i.getBoundingClientRect();if(r.top+scrollY<1500&&r.width>150)i.style.visibility='hidden'}})")
        pg.add_style_tag(content='.page-section:first-of-type *:not(.mmh):not(.mmh *)::before,.page-section:first-of-type *:not(.mmh):not(.mmh *)::after,.page-section:first-of-type::before,.page-section:first-of-type::after{background-image:none!important;content:none!important}')
        print(pg.evaluate("(()=>{var e=document.elementsFromPoint(innerWidth*0.58,330).slice(0,5).map(e=>e.tagName+'.'+String(e.className).slice(0,40)+' '+getComputedStyle(e).backgroundImage.slice(0,50)+' '+getComputedStyle(e,'::before').backgroundImage.slice(0,40));return e})()"))
        pg.wait_for_timeout(3500)
        print(n,pg.evaluate("[document.documentElement.scrollWidth,getComputedStyle(document.querySelector('.mmh h1')).fontFamily,document.querySelector('.mmh').getBoundingClientRect().height]"))
        hh=pg.evaluate("document.querySelector('.mmh').getBoundingClientRect().bottom+scrollY")
        pg.screenshot(path=f'home-hero-{n}.png',full_page=True,clip={'x':0,'y':0,'width':w,'height':min(hh+60,2400)})
    b.close()
