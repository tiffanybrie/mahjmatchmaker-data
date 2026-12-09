from playwright.sync_api import sync_playwright
add=open('install-block.html').read()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,n,sc in [(1280,860,'desktop',1),(390,844,'phone',2)]:
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc); pg.goto('https://www.mahjmatchmaker.com/',wait_until='commit',timeout=90000); pg.wait_for_timeout(5000)
        pg.evaluate("""h=>{var sec=document.querySelector('h1').closest('.page-section');var fe=sec.querySelector('.fluid-engine');var d=document.createElement('div');d.className='fe-block';d.innerHTML='<div class="sqs-block code-block"><div class="sqs-block-content">'+h+'</div></div>';fe.appendChild(d);d.querySelectorAll('style').forEach(s=>document.head.appendChild(s.cloneNode(true)));}""",add)
        pg.wait_for_timeout(3500)
        print(n,pg.evaluate("[document.documentElement.scrollWidth,document.querySelector('.mmh').getBoundingClientRect().top+scrollY,document.querySelector('.mmh').closest('.page-section').getBoundingClientRect().height]"))
        hh=pg.evaluate("document.querySelector('.mmh').closest('.page-section').getBoundingClientRect().bottom+scrollY")
        pg.screenshot(path=f'install-{n}.png',full_page=True,clip={'x':0,'y':0,'width':w,'height':min(hh+80,2400)})
    b.close()
