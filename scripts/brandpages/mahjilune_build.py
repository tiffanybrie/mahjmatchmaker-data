# Mahjilune code page V1, STAGED (Dec 1 2026 ~2am). Brand reached out to Tiffany on Instagram; she applied via their GoAffPro
# (store ID 7198226, Pending). Publish the moment GoAffPro shows Approved (NEW BRAND PAGE rule). Facts from mahjilune.com
# products.json read in her Chrome Dec 1. Percent off NOT known yet: fill PCT from the approval / GoAffPro before publishing.
import json, re, html as H, os
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tpl=open(f'{REPO}/brand-pages/mahj-pit.html').read()
style=re.search(r'<style.*?</style>',tpl,re.S).group(0)
E=H.escape
PCT=os.environ.get('PCT','')  # e.g. '10% off' once known
off=(f' for {PCT}' if PCT else '')
CDN='https://cdn.shopify.com/s/files/1/1052/9665/8767/files/'
HOME='https://mahjilune.com/?ref=MAHJMATCH'
def link(h): return f'https://mahjilune.com/products/{h}?ref=MAHJMATCH'
tiles=[]
mats=[('martini','mahjong-permanent-martini.png','Martini','Martini glasses with olives and lemon twists, olive branches and burgundy ribbons, in a pink and burgundy wavy border. $120.'),
('oyster-hour','mahjong-permanent-oyster.png','Oyster Hour','A seaside raw-bar mat: oysters and coastal dining details. $120.'),
('19th-hole','mahjong-permanent-golf.png','19th Hole','Clubhouse charm for golf lovers. $120.'),
('riviera','Mockup4_9e950527-f865-4b06-9e93-dd2a975355d5.png','Riviera','Sun-soaked Mediterranean coast. $120.'),
('peacock','Mockup4_1.png','Peacock','Vintage-style peacock plumage. $120.'),
('seahorse','64482ef8-il_fullxfull.8752175638_mat7.jpg','Seahorse','A coastal seahorse print. $120.'),
('sweetheart','Mockup2_5.png','Sweetheart','Heart-shaped chocolate boxes, gingham bows, love notes and cherry-topped coupes on soft pink, with a red border. $120.'),
('cheers','Mockup2_4.png','Cheers','Champagne coupes, pink bows and midnight sparkle. $120.'),
('lucky-lantern','Mockup2_3.png','Lucky Lantern','Lunar New Year lanterns, red envelopes, tassel charms and mandarin oranges on cream. $120.'),
('snow-day','Mockup3_1.png','Snow Day','Snow-capped cottages, frosted pines and wintry charm. $120.'),
('nutcracker','image_2026-11-13_230923226.png','Nutcracker','Nostalgic holiday nutcracker scene. $120.')]
acc=[]
def cards(items):
    o=''
    for h,img,n,d in items:
        o+=f'''<div class="card">
<img src="{CDN}{img}" alt="Mahjilune {H.unescape(n)} mahjong mat" loading="lazy">
<div class="in">
<h3>{n}</h3>
<p>{d}</p>
<a class="go" href="{link(h)}" target="_blank" rel="sponsored noopener">Shop it &rarr;</a>
</div>
</div>
'''
    return o
faq=[("Is there a Mahjilune discount code?","Yes. Use code MAHJMATCH at checkout on mahjilune.com"+off+"."),
("What are Mahjilune mahjong mats like?","Original illustrated designs on a smooth, low-friction polyester surface with a rubber backing and stitched edges, in 31.5 or 33 inches square and 2 mm or 3 mm thick, with a storage bag."),
("Can I combine the code with other offers?","Most shops allow one discount code per order, so the code usually can't be combined with a sale or another code.")]
faqh=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>\n' for q,a in faq)
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
btn=f'<a class="btn" href="{HOME}" target="_blank" rel="sponsored noopener">Visit Mahjilune</a>'
body=f'''{style}
<div class="mmbg">
<div class="hero">
<img src="{CDN}mahjong-permanent-martini.png" style="object-position:50% 50%" alt="Mahjilune Martini mahjong mat">
<div class="hero-txt">
<p class="eyebrow">Brand guide</p>
<h1>Mahjilune</h1>
<p class="dek">Illustrated mahjong mats with a soft vintage feel, from cocktail hour to the holidays. Plus, my Mahjilune discount code for readers.</p>
</div>
</div>
<div class="perk perk-top" style="margin:22px 0 4px">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> at Mahjilune{off}.</p>
{btn}
</div>
<section>
<h2>About Mahjilune</h2>
<div class="note">
<p>Mahjilune makes mahjong mats from original illustrated designs: martinis and oysters, golf and the Riviera, peacocks and seahorses, plus seasonal mats for the holidays, Valentine&rsquo;s Day and Lunar New Year.</p>
<p>Each mat has a smooth, low-friction polyester surface, a rubber backing and stitched edges, comes in 31.5&rdquo; or 33&rdquo; square and 2 mm or 3 mm thick, and ships with a storage bag.</p>
</div>
</section>
<section>
<h2>Mahjilune mahjong mats</h2>
<div class="grid">
{cards(mats)}</div>
</section>
<section>
<h2>Mahjilune Discount Code</h2>
<div class="perk">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> at Mahjilune{off}. Shop through my link so the code tracks.</p>
{btn}
</div>
</section>
<section>
<h2>Questions about Mahjilune</h2>
{faqh}</section>
<section>
<h2>More brands I love</h2>
<div class="more">
<a href="/oh-my-mahjong-discount-code">Oh My Mahjong</a>
<a href="/miss-mahjong-discount-code">Miss Mahjong</a>
<a href="/my-fair-mahjong-discount-code">My Fair Mahjong</a>
<a href="/peace-love-mahjong-discount-code">Peace Love Mahjong</a>
<a href="/mahj-mood-discount-code">Mahj Mood</a>
<a href="/mahjong-discount-codes">All brands &rarr;</a>
</div>
</section>
<p class="small">Mahj Matchmaker may earn a commission when you shop through these links, at no extra cost to you. Thank you for supporting the tile match mock-ups and inspiration I share with the community.</p>
</div>
<script type="application/ld+json">{ld}</script>
'''
open(f'{REPO}/brand-pages/mahjilune.html','w').write(body)
json.dump({"title":"Mahjilune Discount Code: MAHJMATCH | Mahj Matchmaker","url":"/mahjilune-discount-code",
 "description":"Mahjilune discount code MAHJMATCH"+(f" for {PCT}" if PCT else "")+" on illustrated mahjong mats: Martini, Oyster Hour, 19th Hole, Riviera, Peacock and seasonal designs.",
 "status":"V1 STAGED Dec 1 2026; publish on GoAffPro approval (fill PCT first)."},open(f'{REPO}/brand-pages/mahjilune-seo.json','w'),indent=1,ensure_ascii=False)
print('ok',len(body))
