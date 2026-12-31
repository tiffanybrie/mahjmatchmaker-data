"""January Blues home band, PREVIEW ONLY (Dec 31 2026). Injects the band into the live home page in a headless browser and screenshots it.
Goes live only on Tiffany's yes, with the Sunday Blues album. Album links must be 200 before publish."""
import base64,sys
from playwright.sync_api import sync_playwright
A='/home/claude/mahjmatchmaker-data/assets/covers/'
C=[('albums/uniform-v3/gatsby.jpg','/gatsby-mahjong-tile-matches'),('albums/uniform-v3/deco-indigo.jpg','/deco-indigo-mahjong-tile-matches'),('drafts-dec19/sunday-blues-cover.jpg','/sunday-blues-mahjong-tile-matches'),('albums/uniform-v3/osler.jpg','/osler-mahjong-tile-matches'),('albums/uniform-v3/lola.jpg','/lola-mahjong-tile-matches')]
from PIL import Image; import io
def u(f):
    i=Image.open(A+f).convert('RGB'); i.thumbnail((600,750)); b=io.BytesIO(); i.save(b,'JPEG',quality=88); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
F=base64.b64encode(open('/home/claude/mahjmatchmaker-data/assets/fonts/CaprasimoMM.woff2','rb').read()).decode()  # straight J (Tiffany Nov 23)
CSS='@font-face{font-family:"Caprasimo MM";src:url(data:font/woff2;base64,'+F+')}'+'''.jb{background:#eaf4fc;border-radius:24px;padding:44px 40px;margin:0 auto 46px;display:grid;grid-template-columns:1fr 1.25fr;gap:34px;align-items:center;overflow:hidden;position:relative}
.jb:before{content:"";position:absolute;left:0;right:0;top:0;height:8px;background:linear-gradient(90deg,#1d4584 0 25%,#2f6fc4 0 50%,#5fb4e6 0 75%,#2fb0a2 0)}
.jb .e{font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:14px;color:#2f6fc4;margin:0 0 8px}
#mmhome .jb h2{text-align:left;font-size:clamp(2.3rem,4.4vw,3.6rem);margin:0 0 12px;color:#1d4584;font-family:'Caprasimo MM'!important;font-style:normal;font-weight:400}
.jb .p{font-size:19px;line-height:1.5;color:#1f3a6b;margin:0 0 22px;max-width:420px}
.jb .f{position:relative;height:360px}.jb .f a{position:absolute;left:50%;top:50%;width:200px;margin:-125px 0 0 -100px;border-radius:12px;overflow:hidden;box-shadow:0 10px 26px rgba(29,69,132,.28);display:block}
.jb .f img{display:block;width:100%}
.jb .f a:nth-child(1){transform:translate(-205px,22px) rotate(-14deg)}.jb .f a:nth-child(2){transform:translate(-112px,-4px) rotate(-7deg);z-index:1}.jb .f a:nth-child(3){transform:scale(1.22);z-index:3}.jb .f a:nth-child(4){transform:translate(112px,-4px) rotate(7deg);z-index:1}.jb .f a:nth-child(5){transform:translate(205px,22px) rotate(14deg)}
@media(max-width:760px){.jb{grid-template-columns:1fr;padding:34px 18px 28px;gap:6px;text-align:center}#mmhome .jb h2{text-align:center}.jb .f{order:-1;height:255px}.jb .p{margin:0 auto 20px}.jb .f a{width:128px;margin:-80px 0 0 -64px}.jb .f a:nth-child(1){transform:translate(-112px,14px) rotate(-14deg)}.jb .f a:nth-child(2){transform:translate(-62px,-2px) rotate(-7deg)}.jb .f a:nth-child(4){transform:translate(62px,-2px) rotate(7deg)}.jb .f a:nth-child(5){transform:translate(112px,14px) rotate(14deg)}}'''
H='<section class="jb" aria-label="January Blues"><style>'+CSS+'</style><div><p class="e">New year, new tile series</p><h2>January Blues</h2><p class="p">A month of blue tile sets, each one matched with mats and racks. First up: Sunday Blues.</p><a class="mmh-btn" href="/blue-mahjong-tile-matches">See the blue tile matches</a></div><div class="f">'+''.join(f'<a href="{l}"><img src="{u(f)}" alt=""></a>' for f,l in C)+'</div></section>'
open('/home/claude/mahjmatchmaker-data/site/livepatch/january-blues/band.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in(1280,390):
        g=b.new_context(viewport={'width':w,'height':1000},device_scale_factor=2).new_page(); g.route('https://script.google.com/**',lambda r:r.abort())
        r=g.goto(f'https://www.mahjmatchmaker.com/?pv={w}',wait_until='domcontentloaded',timeout=60000); print(r.status); g.wait_for_timeout(4500)
        g.evaluate('''h=>{const s=[...document.querySelectorAll('#mmhome section')].find(x=>/New Tile Match Albums/.test(x.innerText));s.insertAdjacentHTML('beforebegin',h);window.scrollTo(0,s.offsetTop)}''',H); g.wait_for_timeout(2500)
        e=g.locator('.jb'); e.scroll_into_view_if_needed(); g.wait_for_timeout(1200); bx=e.bounding_box(); y=bx['y']+g.evaluate('scrollY')
        g.screenshot(path=f'/tmp/jb_{w}.png',full_page=True,clip={'x':0,'y':y-30,'width':w,'height':bx['height']+260})
    b.close()
