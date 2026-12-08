from playwright.sync_api import sync_playwright
add=open('hero.html').read()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,n,sc in [(1280,860,'desktop',1),(390,844,'phone',2)]:
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc); pg.goto('https://www.mahjmatchmaker.com/',wait_until='domcontentloaded',timeout=60000); pg.wait_for_timeout(5000)
        pg.evaluate("""h=>{var h1=document.querySelector('h1');var sec=h1.closest('.page-section');var fe=sec.querySelector('.fluid-engine');var d=document.createElement('div');d.innerHTML=h;fe.parentNode.insertBefore(d,fe);fe.style.display='none';
          document.querySelectorAll('header a').forEach(a=>{if(a.textContent.trim()==='Mahjong Matches')a.textContent='Match Albums'});}""",add)
        pg.wait_for_timeout(3500)
        print(n,pg.evaluate("[document.documentElement.scrollWidth,getComputedStyle(document.querySelector('.mmh h1')).fontFamily,document.querySelector('.mmh').getBoundingClientRect().height]"))
        hh=pg.evaluate("document.querySelector('.mmh').getBoundingClientRect().bottom+scrollY")
        pg.screenshot(path=f'home-hero-{n}.png',full_page=True,clip={'x':0,'y':0,'width':w,'height':min(hh+60,2400)})
    b.close()
