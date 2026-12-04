# Sweet Jojo Mahjong code page V1 (Dec 4 2026). Approved Dec 4 11:41am ET (UpPromote); code MAHJMATCH, shoppers save 10%
# (Tiffany, Dec 4 12:46pm), 10% commission. Facts only from sweetjojomahjong.com (products.json read Dec 4 2026: 98 items,
# titles, prices and images). Picks are Claude's, NOT Tiffany's favorites: sent to her for her personal note
# (config/brand-page-reviews.json). Built to the LOCKED code-page standard (CLAUDE.md "ONE STANDARD FOR EVERY CODE PAGE"):
# top pink box with ONE verified sentence, visible FAQ answer with the date, SEO description with the date, schema dateModified.
import json, re, html as H, os
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tpl=open(f'{REPO}/brand-pages/mahj-pit.html').read()
style=re.search(r'<style.*?</style>',tpl,re.S).group(0)
E=H.escape
ISO='2026-12-04'; LONG='December 4, 2026'
REF='sca_ref=12665306.DKXh0PCIjG055V'
CDN='https://cdn.shopify.com/s/files/1/0703/0685/7037/files/'
def link(h): return f'https://sweetjojomahjong.com/products/{h}?{REF}'
tiles=[('blue-art-deco-collection-american-mahjong-tile-set-160pc','Deco-TEAL_Mahj_MAIN_LARGE_6b3662bd-3344-45c2-9577-ec9795bff63b.jpg','Blue Art Deco Collection Tile Set','American mahjong set of 160 layered acrylic tiles, 1.26 inches, with a travel bag. $249.99.'),
('blue-coastal-paradise-collection-american-mahjong-tile-set-160pc','CoastalParadise-BU_Mahj_MAIN_LARGE_e254edd7-7864-4611-9232-f0030d0ee6f9.jpg','Blue Coastal Paradise Collection Tile Set','American mahjong set of 160 layered acrylic tiles, 1.26 inches, with a travel bag. $249.99.'),
('mahj-italiansummer-bu-american-mahjong-tile-set','ItalianSummer-BU_Mahjong_Main_LARGE_TEMP_e6e8fb20-c233-45a0-85fa-a245a447e7b6.jpg','Blue Italian Summer Collection Tile Set','American mahjong set of 160 layered acrylic tiles, 1.26 inches, with a travel bag. $229.99.')]
mats=[('blue-art-deco-collection-mahjong-mat-for-table-shipped-rolled','Deco-TEAL_MahjMat_MAIN_LARGE_6b048f17-a54d-441e-acd2-20b9503d3d5b.jpg','Blue Art Deco Collection Mat','A mahjong table mat made to go with the Art Deco tiles. Ships rolled. $59.99.'),
('blue-coastal-paradise-collection-mahjong-mat-for-table-shipped-rolled','CoastalParadise-BU_MahjMat_MAIN_LARGE_6d726a69-55ab-46a1-99a2-d5853e14a2c7.jpg','Aqua Blue Coastal Paradise Collection Mat','A mahjong table mat made to go with the Coastal Paradise tiles. Ships rolled. $59.99.'),
('mahjmat-italiansummer-bu-lemon-mahjong-mat-for-table','ItalianSummer-BU-LEMON_MahjMat_MAIN_LARGE_74feb50a-c574-46f5-95ec-eb63be155110.jpg','Blue Italian Summer Lemon Print Mat','A lemon-print mahjong table mat from the Italian Summer collection. $59.99.')]
racks=[('20in-black-wooden-mahjong-racks-with-pushers-travel-bag-set-of-4','BK_MahjRack20_MAIN_LARGE_51c8f509-e0d5-443a-9d04-bf79276ac28a.jpg','20-inch Black Wooden Racks','Set of 4 wooden racks with pushers and a travel bag. $79.99.'),
('18in-white-wooden-mahjong-racks-with-pushers-travel-bag-set-of-4','WH_MahjRack20_MAIN_LARGE_b560cd90-b1b2-4b71-92a4-489115b76148.jpg','18-inch White Wooden Racks','Set of 4 wooden racks with pushers and a travel bag. $74.99.')]
def cards(items):
    o=''
    for h,img,n,d in items:
        o+=f'''<div class="card">
<img src="{CDN}{img}" alt="Sweet Jojo Mahjong {E(n)}" loading="lazy">
<div class="in">
<h3>{E(n)}</h3>
<p>{d}</p>
<a class="go" href="{link(h)}" target="_blank" rel="sponsored noopener">Shop it &rarr;</a>
</div>
</div>
'''
    return o
faq=[("Is there a Sweet Jojo Mahjong discount code?",f"Yes. The Sweet Jojo Mahjong discount code is MAHJMATCH, verified {LONG}. It saves 10% at sweetjojomahjong.com."),
("How do I use code MAHJMATCH at Sweet Jojo Mahjong?","Add your tiles, mat or racks to your cart at sweetjojomahjong.com, type MAHJMATCH in the discount code box at checkout, and tap Apply before you pay."),
("What kinds of tile sets does Sweet Jojo Mahjong sell?","American mahjong tile sets of 160 tiles. The Art Deco, Coastal Paradise and Italian Summer sets are layered acrylic, 1.26 inches, and come with a travel bag; the shop also sells melamine sets at a lower price."),
("Does Sweet Jojo sell mats and racks to match the tiles?","Yes. Many tile collections have a matching mahjong table mat, and the shop sells wooden racks with pushers in sets of 4."),
("Can I combine the code with other offers?","Most shops allow one discount code per order, so the code usually can't be combined with a sale or another code.")]
faqh=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>\n' for q,a in faq)
desc=f"Sweet Jojo Mahjong discount code MAHJMATCH for 10% off tiles, mats and racks, verified {LONG}. A thank-you for Mahj Matchmaker readers."
ld=json.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"WebPage","@id":"https://www.mahjmatchmaker.com/sweet-jojo-mahjong-discount-code#webpage","url":"https://www.mahjmatchmaker.com/sweet-jojo-mahjong-discount-code","name":"Sweet Jojo Mahjong Discount Code","description":desc,"dateModified":ISO},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]},ensure_ascii=False)
btn=f'<a class="btn" href="https://sweetjojomahjong.com/?{REF}" target="_blank" rel="sponsored noopener">Visit Sweet Jojo Mahjong</a>'
body=f'''{style}
<div class="mmbg">
<div class="hero">
<img src="{CDN}Deco-TEAL_Mahj_MAIN_LARGE_6b3662bd-3344-45c2-9577-ec9795bff63b.jpg" style="object-position:50% 50%" alt="Sweet Jojo Mahjong Blue Art Deco tiles">
<div class="hero-txt">
<p class="eyebrow">Brand guide</p>
<h1>Sweet Jojo Mahjong</h1>
<p class="dek">American mahjong tiles with matching mats, racks and bags. Plus, my Sweet Jojo discount code for readers.</p>
</div>
</div>
<div class="perk perk-top" id="code" style="margin:22px 0 4px">
<p style="margin-bottom:14px">&#10003; <strong>Sweet Jojo Mahjong discount code:</strong> <span class="code">MAHJMATCH</span> for 10% off, verified <time datetime="{ISO}">{LONG}</time>. A thank-you for Mahj Matchmaker readers.</p>
{btn}
</div>
<section>
<h2>About Sweet Jojo Mahjong</h2>
<div class="note">
<p>Sweet Jojo Mahjong sells American mahjong tile sets, with mats and racks made to go with them. Its collections come as a tile set and a matching table mat, so you can start from a set you love and finish the table.</p>
<p>The tile sets are layered acrylic with a travel bag, the mats ship rolled, and the racks are wooden with pushers.</p>
</div>
</section>
<section>
<h2>Sweet Jojo tile sets</h2>
<div class="grid">
{cards(tiles)}</div>
</section>
<section>
<h2>Sweet Jojo mahjong mats</h2>
<div class="grid">
{cards(mats)}</div>
</section>
<section>
<h2>Sweet Jojo racks</h2>
<div class="grid">
{cards(racks)}</div>
</section>
<section>
<h2>Sweet Jojo Mahjong Discount Code</h2>
<div class="perk">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> for 10% off at Sweet Jojo Mahjong. Shop through my link so the code tracks.</p>
{btn}
</div>
</section>
<section>
<h2>Questions about Sweet Jojo Mahjong</h2>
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
open(f'{REPO}/brand-pages/sweet-jojo-mahjong.html','w').write(body)
json.dump({"slug":"/sweet-jojo-mahjong-discount-code","navTitle":"Sweet Jojo Mahjong Discount Code",
 "seoTitle":"Sweet Jojo Mahjong Discount Code: MAHJMATCH | Mahj Matchmaker","seoDescription":desc,
 "codeBlock":"brand-pages/sweet-jojo-mahjong.html (whole file)","made":"2026-12-04 onboarding run (Main)"},open(f'{REPO}/brand-pages/sweet-jojo-mahjong-seo.json','w'),indent=1,ensure_ascii=False)
print('ok',len(body),len(desc))
