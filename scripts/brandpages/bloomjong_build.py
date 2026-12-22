# Bloomjong code page V1 (Dec 22 2026, 1am). Approved on GoAffPro Dec 14; coupon changed to MAHJMATCH by Bloomjong
# Dec 21 10:57pm ET (Gmail thread 1a298b58ee69184c, "You should be all set now"); Main read MAHJMATCH on
# goaffpro.com/affiliate/stores > Bloomjong > View details, Dec 22 12:55am ET. Link https://bloomjong.com/?ref=TIFFANYEMERY.
# DISCOUNT PERCENT NOT KNOWN (their affiliate page gives no number; never tested at checkout): the page states the code,
# no percent, until Tiffany or Bloomjong gives it. Facts only from bloomjong.com (home, Our Story, products.json), read Dec 22.
# Picks/order are Claude's, NOT Tiffany's favorites (config/brand-page-reviews.json).
import json, re, html as H, os
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tpl=open(f'{REPO}/brand-pages/mahj-pit.html').read()
style=re.search(r'<style.*?</style>',tpl,re.S).group(0)
E=H.escape
REF='ref=TIFFANYEMERY'
CDN='https://cdn.shopify.com/s/files/1/0976/2734/1167/files/'
def link(h): return f'https://bloomjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2F{h}%3Fref%3DTIFFANYEMERY'
tiles=[('a-very-merry-mahj-cracker-mahjong-tiles-1','DSC03457_50f0a003-1470-42d7-955e-04edf395944e.jpg?v=1794097742','A Very Merry Mahj-Cracker Tiles','A holiday American mahjong set: 160 engraved, ink-filled acrylic tiles, with two tile shufflers. $428.'),
('american-mahjong-set-a-morning-in-giverny-78308','il_fullxfull.8533206930_bhg1.jpg?v=1789657564','A Morning in Giverny Tiles','A garden-themed set of 160 engraved, ink-filled acrylic tiles with two shufflers. $480. Sold out when I last checked.'),
('amercican-mahjong-set-collection-farmers-00599','il_fullxfull.8256758093_nupa.jpg?v=1783099161','Farmers Market Tiles','Bloomjong&rsquo;s first collection: 160 acrylic tiles with florals, fruit and farm motifs. $407. Sold out when I last checked.')]
mats=[('double-sided-leatherette-american-mahjong-88270','Monet_Mat_front.png?v=1792018223','The Garden Path Mat','Double-sided, 31.5 inches square, with two garden designs. Goes with A Morning in Giverny. $225.'),
('farmers-market-mahjong-mat-double-sided-43793','il_fullxfull.8286146536_cnqq.jpg?v=1785001754','Farmers Market Mat','Double-sided, 31.5 inches square, with two watercolor designs. $145.'),
('meet-me-at-the-nutcracker-double-sided-leatherette-mat','Untitled-October27_2026at18.55.01-5_719e7d64-aa86-4846-8fae-f3bfc257744c.jpg?v=1793836005','Meet Me at the Nutcracker Mat','Double-sided holiday mat, 31.5 inches square, with a storage bag. $168.'),
('alpine-paws-double-sided-leatherette-mat','Resizeimageproject-October27_2026at18.43.42_3e9a4926-c3cc-4265-9535-2b00cb7272f4.png?v=1793836454','Alpine Paws Mat','Double-sided, 31.5 inches square: a winter ski-resort design with a holiday border. $168.'),
('mahj-the-halls-double-sided-neoprene-mat','Untitled-October27_2026at18.55.01-11_64b324ea-ac02-41fa-9964-64aa98fb0e7b.jpg?v=1793836284','Mahj the Halls Mat','Double-sided holiday mat, 31.5 inches square, with a velvet storage bag. $145.')]
racks=[('opalescent-scalloped-racks','Resizeimageproject-October27_2026at18.43.42-7.png?v=1795498830','Opalescent Scalloped Racks','Iridescent acrylic racks in 17.5 or 20 inch lengths. Four racks and four scalloped magnetic pushers, with a velvet bag. $135.'),
('sea-glass-wave-shaped-magnetic-mahjong-racks','DSC03468.jpg?v=1794096968','Sea Glass Racks','Translucent aqua-green acrylic racks with wave-shaped magnetic pushers. Set of four. $125.'),
('poolside-confetti-racks','alterthebackgroundandlightin830616YkP.png?v=1793112720','Poolside Confetti Racks','Ocean-blue pearlescent racks with a double-scalloped edge and magnetic pushers. Set of four. $125.'),
('pink-lemonade-confetti-racks','Firefly_GeminiFlash_alterthebackgroundandlighting_soitisacleane-commercephotoshot.naturalsu73617-3.png?v=1792793042','Pink Lemonade Confetti Racks','Pink pearlescent racks with a double-scalloped edge and magnetic pushers. Set of four. $125.'),
('honeycomb-confetti-racks','Firefly_GeminiFlash_alterthebackgroundandlighting_soitisacleane-commercephotoshot.naturalsu73617-7.png?v=1792792879','Honeycomb Confetti Racks','Amber pearlescent racks with a double-scalloped edge and magnetic pushers. Set of four. $125.'),
('rosewater-confetti-racks','Firefly_GeminiFlash_alterthebackgroundandlighting_soitisacleane-commercephotoshot.naturalsu73617-5.png?v=1792792406','Rosewater Confetti Racks','Pearlescent racks with a double-scalloped edge and magnetic pushers. Set of four. $125.')]
acc=[('ceramic-hibiscus-dice-dishes','Resizeimageproject-October27_2026at18.43.42-6.png?v=1793741729','Ceramic Hibiscus Dice Dishes','A glossy ceramic dice dish with sculpted flowers, in Coral or Blush Blossom. $20.'),
('just-one-more-round-mahjong-tile-shufflers','Firefly_Gemini_Flash_edit_the_lighting_and_background_of_this_image_as_needed_for_a_clean_product_e-commer_234362.png?v=1792427969','&ldquo;Just One More Round&rdquo; Tile Shufflers','A pack of two illustrated tile shufflers. $16.'),
('champagne-company-coasters','Dauchsund_coaster.png?v=1792421355','Champagne &amp; Company Coasters','A pack of 24 thick paper coasters. $18.')]
def cards(items):
    o=''
    for h,img,n,d in items:
        alt=H.unescape(n)
        o+=f'''<div class="card">
<img src="{CDN}{img}" alt="Bloomjong {E(alt)}" loading="lazy">
<div class="in">
<h3>{n}</h3>
<p>{d}</p>
<a class="go" href="{link(h)}" target="_blank" rel="sponsored noopener">Shop it &rarr;</a>
</div>
</div>
'''
    return o
faq=[("Is there a Bloomjong discount code?","Yes. The Bloomjong discount code is MAHJMATCH, verified December 22, 2026. Use it at checkout on bloomjong.com."),
("What does Bloomjong make?","American mahjong tile sets, double-sided mats, acrylic racks with magnetic pushers, and hosting accessories like dice dishes, tile shufflers and coasters."),
("How many tiles are in a Bloomjong set?","Bloomjong's tile sets have 160 engraved, ink-filled acrylic tiles, and come with two tile shufflers."),
("Is there a mat that matches A Morning in Giverny?","Yes. The Garden Path is a double-sided mat with two garden designs, made as part of the same collection."),
("What size are Bloomjong's mats and racks?","The mats are 31.5 inches square and double-sided. Most racks come in 17.5 or 20 inch lengths, sold as a set of four with four magnetic pushers."),
("Can I combine the code with other offers?","Most shops allow one discount code per order, so the code usually can't be combined with a sale or another code.")]
faqh=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>\n' for q,a in faq)
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","dateModified":"2026-12-22","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
btn=f'<a class="btn" href="https://bloomjong.com/discount/MAHJMATCH?redirect=%2F%3Fref%3DTIFFANYEMERY" target="_blank" rel="sponsored noopener">Visit Bloomjong</a>'
body=f'''{style}
<div class="mmbg">
<div class="hero">
<img src="{CDN}Monet_Mat_front.png?v=1792018223" style="object-position:50% 50%" alt="Bloomjong The Garden Path mahjong mat">
<div class="hero-txt">
<p class="eyebrow">Brand guide</p>
<h1>Bloomjong</h1>
<p class="dek">Illustrated American mahjong tiles, double-sided mats and scalloped racks. Plus, my Bloomjong discount code for readers.</p>
</div>
</div>
<div class="perk perk-top" style="margin:22px 0 4px">
<p style="margin-bottom:14px">&#10003; <strong>Bloomjong discount code:</strong> <span class="code">MAHJMATCH</span>, verified <time datetime="2026-12-22">December 22, 2026</time>. A thank-you for Mahj Matchmaker readers.</p>
{btn}
</div>
<section>
<h2>About Bloomjong</h2>
<div class="note">
<p>Bloomjong was started by two cousins, Jessica and Suelin, who grew up with mahjong and design their sets as a celebration of the game and of their Chinese heritage. The artwork is original and made in house.</p>
<p>The shop is built around collections: Farmers Market came first, then A Morning in Giverny, then a holiday collection. Each one has tiles and a double-sided mat, and there is a full line of acrylic racks with magnetic pushers.</p>
</div>
</section>
<section>
<h2>Bloomjong tile sets</h2>
<div class="grid">
{cards(tiles)}</div>
</section>
<section>
<h2>Bloomjong mahjong mats</h2>
<div class="grid">
{cards(mats)}</div>
</section>
<section>
<h2>Bloomjong racks and pushers</h2>
<div class="grid">
{cards(racks)}</div>
</section>
<section>
<h2>For the host</h2>
<div class="grid">
{cards(acc)}</div>
</section>
<section>
<h2>Bloomjong Discount Code</h2>
<div class="perk">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> at checkout at Bloomjong. Shop through my link so the code tracks.</p>
{btn}
</div>
</section>
<section>
<h2>Questions about Bloomjong</h2>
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
open(f'{REPO}/brand-pages/bloomjong.html','w').write(body)
json.dump({"title":"Bloomjong Discount Code: MAHJMATCH | Mahj Matchmaker","url":"/bloomjong-discount-code",
 "description":"Bloomjong discount code: MAHJMATCH, verified December 22, 2026. Illustrated American mahjong tiles, double-sided mats and scalloped acrylic racks.",
 "status":"V1 built Dec 22 2026 by Main; percent not known yet."},open(f'{REPO}/brand-pages/bloomjong-seo.json','w'),indent=1,ensure_ascii=False)
print('ok',len(body))
