# Lemondrop Mahjong Co. code page V1 (Dec 1 2026, 1am; approved Nov 25, code MahjMatch 10% off per Kari's email,
# Gmail thread 1a215f39684caad3). Facts only from lemondropmahjongco.com (homepage/about + products.json), read Dec 1 2026.
# Affiliate link (UpPromote sca_ref) from config/partners-pipeline.json. Picks are Claude's, NOT Tiffany's favorites:
# sent to her for her personal note (config/brand-page-reviews.json).
import json, re, html as H, os
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tpl=open(f'{REPO}/brand-pages/mahj-pit.html').read()
style=re.search(r'<style.*?</style>',tpl,re.S).group(0)
E=H.escape
REF='sca_ref=12727873.yV06Zj0ibIwHM'
CDN='https://cdn.shopify.com/s/files/1/0803/6797/6698/files/'
def link(h): return f'https://lemondropmahjongco.com/products/{h}?{REF}'
tiles=[('ohh-la-la-tiles','ooh-la-tiles-tile-226.webp?v=1792174388','Ooh La La! Tiles','A Paris-themed American mahjong set: white acrylic tiles, laser engraved and hand painted, inspired by caf&eacute;-lined streets and patisserie windows. $350.'),
('ooh-la-la-tile-and-mat-bundle','ooh-la-tile-and-mat-bundle-929.webp?v=1792174406','Ooh La La! Tile and Mat Bundle','The Paris tiles with the matching Paris neoprene mat. $410.')]
mats=[('paris-mahjong-mat','paris-mahjong-mat-364.webp?v=1792175011','Paris Mahjong Mat','Soft florals and Parisian architectural details on non-slip neoprene. Made to match the Ooh La La! tiles. $75.'),
('midnight-botanicals-mat','midnight-botanicals-mat-mahjong-992.webp?v=1792174544','Midnight Botanicals Mat','Pink, plum, lavender and green florals around a deep navy center. $80.'),
('peaky-bams','well-plaid-mat-mahjong-858.webp?v=1792298384','Well Plaid Mat','Slate blue-gray and warm brown plaid with a diamond center. 33-inch, 3 mm neoprene. $80.'),
('floral-affair-mat','floral-affair-mat-mahjong-598.webp?v=1792174938','Floral Affair Mat','A neoprene mahjong mat in a full floral print. $80.'),
('mahjic-carpet-mat','mahjic-carpet-mat-mahjong-548.webp?v=1792174573','Mahjic Carpet Mat','A rug-inspired neoprene mahjong mat. $80.'),
('teal-of-the-wild-mahjong-mat','teal-of-the-wild-mahjong-mat-416.webp?v=1792174833','Teal of the Wild Mat','A teal neoprene mahjong mat. $80.')]
acc=[('woven-neoprene-carry-all-bag-and-pouch','woven-neoprene-carry-all-bag-and-pouch-arctic-blue-accessories-669.webp?v=1792175267','Woven Neoprene Carry-All Bag and Pouch','Fits tiles, racks, mat and accessories, with a matching tile pouch. $140.'),
('mahjong-card-holder','mahjong-card-holder-pink-accessories-568.webp?v=1792174446','Mahjong Card Holder','Holds your card upright at the table. $17.')]
def cards(items):
    o=''
    for h,img,n,d in items:
        o+=f'''<div class="card">
<img src="{CDN}{img}" alt="Lemondrop Mahjong Co. {E(n)}" loading="lazy">
<div class="in">
<h3>{E(n)}</h3>
<p>{d}</p>
<a class="go" href="{link(h)}" target="_blank" rel="sponsored noopener">Shop it &rarr;</a>
</div>
</div>
'''
    return o
faq=[("Is there a Lemondrop Mahjong Co. discount code?","Yes. Use code MAHJMATCH at checkout on lemondropmahjongco.com for 10% off."),
("What are the Lemondrop Ooh La La! tiles?","A Paris-themed American mahjong set. Lemondrop makes the tiles from white acrylic, laser engraves them and hand paints each one."),
("Is there a mat that matches the Paris tiles?","Yes. The Paris Mahjong Mat was made to go with the Ooh La La! tiles, and Lemondrop sells the two together as the Ooh La La! Tile and Mat Bundle."),
("What are Lemondrop's mahjong mats made of?","Lemondrop's mats are neoprene with a non-slip rubber backing; the Well Plaid mat is 33 inches square and 3 mm thick."),
("Can I combine the code with other offers?","Most shops allow one discount code per order, so the code usually can't be combined with a sale or another code.")]
faqh=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>\n' for q,a in faq)
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
btn=f'<a class="btn" href="https://lemondropmahjongco.com?{REF}" target="_blank" rel="sponsored noopener">Visit Lemondrop</a>'
body=f'''{style}
<div class="mmbg">
<div class="hero">
<img src="{CDN}ooh-la-tile-and-mat-bundle-929.webp?v=1792174406" style="object-position:50% 50%" alt="Lemondrop Mahjong Co. Ooh La La! Paris tiles and mat">
<div class="hero-txt">
<p class="eyebrow">Brand guide</p>
<h1>Lemondrop Mahjong Co.</h1>
<p class="dek">Paris-themed, hand-painted mahjong tiles and neoprene mats. Plus, my Lemondrop discount code for readers.</p>
</div>
</div>
<div class="perk perk-top" style="margin:22px 0 4px">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> for 10% off at Lemondrop Mahjong Co.</p>
{btn}
</div>
<section>
<h2>About Lemondrop Mahjong Co.</h2>
<div class="note">
<p>Lemondrop started after a trip to Paris. Its founder came home wanting a Paris-themed mahjong set, couldn&rsquo;t find one, and started sketching one out with friends. Those sketches became the Ooh La La! tiles.</p>
<p>The shop now carries the Paris tiles, a matching Paris mat, a line of neoprene mahjong mats, and bags and accessories for game night.</p>
</div>
</section>
<section>
<h2>Lemondrop tile sets</h2>
<div class="grid">
{cards(tiles)}</div>
</section>
<section>
<h2>Lemondrop mahjong mats</h2>
<div class="grid">
{cards(mats)}</div>
</section>
<section>
<h2>Bags and accessories</h2>
<div class="grid">
{cards(acc)}</div>
</section>
<section>
<h2>Lemondrop Discount Code</h2>
<div class="perk">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> for 10% off at Lemondrop Mahjong Co. Shop through my link so the code tracks.</p>
{btn}
</div>
</section>
<section>
<h2>Questions about Lemondrop Mahjong Co.</h2>
{faqh}</section>
<section>
<h2>More brands I love</h2>
<div class="more">
<a href="/oh-my-mahjong-discount-code">Oh My Mahjong</a>
<a href="/miss-mahjong-discount-code">Miss Mahjong</a>
<a href="/my-fair-mahjong-discount-code">My Fair Mahjong</a>
<a href="/bam-bird-boutique-discount-code">Bam Bird Boutique</a>
<a href="/peace-love-mahjong-discount-code">Peace Love Mahjong</a>
<a href="/mahj-mood-discount-code">Mahj Mood</a>
<a href="/mahjong-discount-codes">All brands &rarr;</a>
</div>
</section>
<p class="small">Mahj Matchmaker may earn a commission when you shop through these links, at no extra cost to you. Thank you for supporting the tile match mock-ups and inspiration I share with the community.</p>
</div>
<script type="application/ld+json">{ld}</script>
'''
open(f'{REPO}/brand-pages/lemondrop-mahjong-co.html','w').write(body)
json.dump({"title":"Lemondrop Mahjong Co. Discount Code: MAHJMATCH | Mahj Matchmaker","url":"/lemondrop-mahjong-discount-code",
 "description":"Lemondrop Mahjong Co. discount code MAHJMATCH for 10% off Paris-themed hand-painted mahjong tiles, mats and accessories.",
 "status":"V1 built Dec 1 2026 by Main; publish same night."},open(f'{REPO}/brand-pages/lemondrop-mahjong-co-seo.json','w'),indent=1,ensure_ascii=False)
print('ok',len(body))
