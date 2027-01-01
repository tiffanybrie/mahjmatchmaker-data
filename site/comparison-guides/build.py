import json,html
from PIL import Image
S='/home/claude/rg/'; wood=json.load(open(S+'wood.json'))
WP={'Bam Bird Boutique Walnut':'s/w-bam-bird-boutique-walnut','My Fair Mahjong Natural Wood':'s/w-my-fair-mahjong-natural-wood','Sweet Jojo Cherry Stain':'s/w-sweet-jojo-cherry-stain','Bird & Bamboo Provincial':'app/w-bird-bamboo-provincial','Bird & Bamboo Dark Walnut':'app/w-bird-bamboo-dark-walnut','Sweet Jojo Dark Brown':'s/w-sweet-jojo-dark-brown','Tigre de Tartan Rich Raisin':'s/w-tigre-de-tartan-rich-raisin','Peace Love Mahjong Oak':'s/w-peace-love-mahjong-oak','Sweet Jojo Light Brown':'s/w-sweet-jojo-light-brown','Middle & Main Beechwood':'s/w-middle-main-beechwood','Bird & Bamboo Weathered Oak':'app/w-bird-bamboo-weathered-oak','Bird & Bamboo Clear':'app/w-bird-bamboo-clear','Peace Love Mahjong Acrylic Burl':'s/w-peace-love-mahjong-acrylic-burl','Oh My Mahjong Burl':'s/w-oh-my-mahjong-burl'}
W=[(a,b,c,d,WP[b]) for a,b,c,d in wood]
B,A,D,X='Blonde','Amber and orange','Deep and dark','Something different'; I='in stock'; O='sold out today'
T=[(B,'Mahjong Register Blonde Tortoise',f'20 inch · $135 · {O}','Scalloped pusher. Lightest ground, small spots.','s/regblonde'),
(B,'Miss Mahjong Blonde Tortoise',f'20 inch · $150 · {O}','','new/mmblonde'),
(B,'Miss Mahjong Blonde Tortoise and Brass',f'20 inch · $175 · {O}','Brass corners.','s/card-miss-mahjong-blonde-tortoise-brass'),
(B,'Sunday Mahjong Blonde Tortoise',f'20 inch · $169 · {I}','Also a 15.5 inch mini at $159.','new/sblonde'),
(B,'Oh My Mahjong Blond Tortoise',f'18.5 inch · $110 · {I}','Biggest spots, close to cream and black. Close-up photo.','s/ommblond'),
(B,'Virora Classic Tortoiseshell',f'$109 · {I} · length not on their site','Pinker than the other blondes. Scalloped pusher.','s/virclassic'),
(B,'Anders Ruff Tortoise','20 inch · price not readable today','Brass corners. Between blonde and brown.','s/card-anders-ruff-tortoise'),
(A,'Mahj Mood Scalloped Tortoise',f'20 inch · $125 · {I}','Light and dark spots together. Scalloped pusher.','new/mahjmood'),
(A,'Virora Orange Tortoiseshell',f'$109 · {I} · length not on their site','The most orange. Scalloped pusher.','s/virorange'),
(A,'Sunday Mahjong Tortoise',f'20 inch · $169 · {I}','Red orange, with their logo on the rack.','new/stort'),
(A,'Middle & Main Hawksbill Heritage',f'20 inch · $98 · {O}','Bright orange with big dark patches.','s/card-middle-main-hawksbill-heritage-tortoise'),
(A,'Miss Mahjong Dark Tortoise and Brass',f'20 inch · $175 · {O}','Brass corners.','s/card-miss-mahjong-brass-tortoise'),
(A,'Mahjong Register Tortoise Club',f'20 inch · $135 · {I}','Small, even spots. Scalloped pusher.','s/regclub'),
(A,'YOLO Mahjong Tortoiseshell',f'20 inch · $128 · {I}','Scalloped pusher.','s/yolo'),
(D,'My Fair Mahjong Tortoiseshell',f'20 inch · $150 · {I}','Mostly black with gold showing through.','s/myfair'),
(D,'Mahjong Row Scalloped Tortoise','20 inch · price not readable today','','s/card-mahjong-row-co-scalloped-tortoise'),
(D,'Miss Mahjong Dark Tortoise',f'20 inch · $150 · {I}','Deep red brown.','s/card-miss-mahjong-dark-tortoise'),
(D,'Oh My Mahjong Tortoise Shell',f'18.5 inch · $110 · {I}','Small, busy spots.','s/card-oh-my-mahjong-tortoise-shell'),
(D,'Noli June Tortoiseshell',f'20 inch · $145 · {I}','Large, soft patches. Close-up photo. Not in Find Your Mat-ch.','s/nolijune'),
(X,'Bam Bird Boutique Lucite Tortoise',f'18.5 inch · $225 · {I}','Clear lucite rack with a tortoise pusher.','s/card-bam-bird-boutique-lucite-tortoise'),
(X,'Mahjong Register Emerald Tortoise',f'20 inch · $135 · {I}','Green tortoise. Scalloped pusher.','s/regemerald')]
e=html.escape
def sec(rows,g):
    o='';cur=None
    for n,(a,b,c,d,p) in enumerate(rows):
        if a!=cur: o+=('</ul>' if cur else '')+f'<h3>{e(a)}</h3><ul>'; cur=a
        im=Image.open(S+p+'.png').convert('RGBA'); im=im.rotate(180) if p=='new/sblonde' else im
        im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()); im.thumbnail((1100,600)); f=f'r/{g}{n}.webp'; im.save(f,quality=88)
        o+=f'<li><img src="{f}" alt="{e(b)} rack" width="{im.width}" height="{im.height}" loading="lazy"><b>{e(b)}</b><span>{e(c)}</span>'+(f'<em>{e(d)}</em>' if d else '')+'</li>'
    return o+'</ul>'
css=open('/home/claude/mm/index.html').read(); wheel=css[css.index('<div class="wheel"'):css.index('</div>',css.index('<div class="wheel"'))+6]
NEXT=[('Pink racks','#f56c8c'),('Blue racks','#2f6fc4'),('Red and orange racks','#e5534b'),('Yellow racks','#f4cd4b'),('Green racks','#57b06f'),('Purple racks','#7f6bcb'),('Acrylics, grouped by what makes each one different','#5fb4e6')]
doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Comparison guides</title>
<meta name="claude:search" content="Gallery of mahjong rack roundups for comparing partner brands side by side: wood racks and tortoise racks, with length, price and stock.">
<link href="https://fonts.googleapis.com/css2?family=Caprasimo&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet"><style>
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#fff;color:#0b2547;font:16px/1.5 Poppins,system-ui,sans-serif;color-scheme:light;overflow-x:clip}}
main{{max-width:860px;margin:0 auto;padding:22px 16px 70px}}h1{{font:400 clamp(34px,9vw,52px)/1.05 Caprasimo,serif;color:#1d4584;margin:0 0 12px}}
.wheel{{display:flex;height:10px;border-radius:9px;overflow:hidden;margin-bottom:16px}}.wheel i{{flex:1}}p{{max-width:62ch;margin:0 0 14px}}
nav{{display:flex;gap:8px;position:sticky;top:0;background:#fff;padding:10px 0;z-index:2}}nav button{{flex:1;min-height:48px;border:2px solid #1d4584;border-radius:12px;background:#fff;color:#1d4584;font:600 16px Poppins,sans-serif;cursor:pointer}}nav button[aria-selected=true]{{background:#1d4584;color:#fff}}
button:focus-visible{{outline:3px solid #f56c8c;outline-offset:2px}}h3{{font:400 25px/1.15 Caprasimo,serif;color:#1d4584;margin:30px 0 12px}}ul{{list-style:none;margin:0;padding:0;display:grid;gap:26px}}
li img{{display:block;width:100%;height:auto;max-height:190px;object-fit:contain;object-position:left}}li b{{display:block;margin-top:8px;font-size:17px}}li span{{display:block;color:#3e5575}}li em{{display:block;font-style:normal}}
.n li{{display:flex;gap:12px;align-items:center}}.n ul{{gap:12px}}.n i{{width:22px;height:22px;border-radius:50%;flex:none}}[hidden]{{display:none}}.s{{font-size:14px;color:#3e5575;margin-top:28px}}
</style></head><body><main>{wheel}<h1>Comparison guides</h1><p>Partner brands' racks, side by side. Each picture comes from the brand's own photo.</p>
<nav role="tablist"><button role="tab" aria-selected="true" aria-controls="wood">Wood</button><button role="tab" aria-selected="false" aria-controls="tort">Tortoise</button><button role="tab" aria-selected="false" aria-controls="next">Coming next</button></nav>
<section id="wood">{sec(W,'w')}</section><section id="tort" hidden>{sec(T,'t')}</section>
<section id="next" class="n" hidden><h3>In this order</h3><ul>{''.join(f'<li><i style="background:{c}"></i>{e(n)}</li>' for n,c in NEXT)}</ul></section>
<p class="s">Prices, lengths and stock read from each store on January 1, 2027.</p></main>
<script>const B=[...document.querySelectorAll('nav button')];B.forEach(b=>b.onclick=()=>{{B.forEach(x=>{{const on=x===b;x.setAttribute('aria-selected',on);document.getElementById(x.getAttribute('aria-controls')).hidden=!on}});scrollTo(0,0)}})</script></body></html>'''
open('index.html','w').write(doc); print(len(W),len(T))
