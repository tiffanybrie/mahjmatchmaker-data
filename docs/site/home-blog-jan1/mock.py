import re
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
h=open('/home/claude/hp/home.html').read(); U=dict(l.split(' ',1) for l in open('u.txt').read().split('\n'))
a=h.index('<h2>From the Blog</h2>'); b=h.index('<p class="mmbl-more">',a)
def card(href,img,k,t,p,pos='center'): return f'<a class="mmbl-c" href="{href}"><img src="{img}?format=750w" alt="{t}" loading="lazy" style="object-position:{pos}"><span class="mmbl-k">{k}</span><b>{t}</b><p>{p}</p><span class="mmbl-go">Read the post &rarr;</span></a>'
new='<style>#mmhome .mmbl-g3{grid-template-columns:repeat(3,minmax(0,1fr))}#mmhome .mmbl .mmh-sub{max-width:none}@media(max-width:900px){#mmhome .mmbl-g3{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:520px){#mmhome .mmbl-g3{grid-template-columns:1fr}}</style><h2>From the Blog</h2><p class="mmh-sub">Buying guides and favorite picks, with links to shop.</p>'
new+=f'<a class="mmbl-feat" href="/blog/mahjong-buying-guide"><img src="{U["15"]}?format=1500w" alt="A mahjong table with matching tiles, mat and racks" loading="lazy" style="object-fit:cover;object-position:50% 62%"><span class="mmbl-ft"><span class="mmbl-now">Featured now</span><span class="mmbl-k">Start here</span><b>Mahjong Buying Guide: Tiles, Mat &amp; Racks That Go Together</b><p>What to pick first, and how to make the pieces match.</p><span class="mmbl-go">Read the post &rarr;</span></span></a><div class="mmbl-g mmbl-g3">'
new+=card('/blog/most-versatile-mahjong-mats',U['10'],'Versatile picks','The Most Versatile Mahjong Mats','Mats that go with almost any tiles.')+card('/blog/my-favorite-mahjong-racks',U['16'],'Favorite picks','My Favorite Mahjong Racks','The racks I reach for, and the tiles they go with.')+card('/blog/most-versatile-mahjong-tiles',U['13'],'Versatile picks','My Most Versatile Tile Sets','Wood, pearl, tortoise and stone sets that go with almost any mat.','50% 30%')+'</div>'
open('new_section.html','w').write(new)
N=h[:a]+new+h[b:]
base='<base href="https://www.mahjmatchmaker.com/">'
for n,x in (('old',h),('new',N)): open(n+'.html','w').write(x.replace('<head>','<head>'+base,1))
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for w in (1280,390):
        for n in ('old','new'):
            pg=br.new_page(viewport={'width':w,'height':900}); pg.goto(f'file:///home/claude/hb/{n}.html',wait_until='domcontentloaded',timeout=60000); pg.wait_for_timeout(5000)
            s=pg.locator('section.mmbl').first; s.scroll_into_view_if_needed(); pg.evaluate("document.querySelectorAll('section.mmbl img').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(4000); s.screenshot(path=f'{n}{w}.png')
            print(w,n,pg.evaluate("(()=>{const p=document.querySelector('section.mmbl .mmh-sub');return [p.getBoundingClientRect().height,getComputedStyle(p).fontSize,getComputedStyle(p).lineHeight]})()"))
