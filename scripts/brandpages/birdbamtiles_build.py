# Bird Bam Tiles code page V1 (Dec 1 2026 ~1:10am; approved Nov 30, Tiffany 6:22pm, code MAHJMATCH 10% off per her dashboard
# screenshots). NOT Bam Bird Boutique, NOT Bird & Bamboo (config/brand-name-guard.json). Facts only from birdbamtiles.com
# products.json, read Dec 1 2026. Links: Simple Affiliate code fdufbg via /discount/MAHJMATCH (the /mahjmatch link's own route).
# Picks are Claude's, NOT Tiffany's favorites: sent to her for her personal note (config/brand-page-reviews.json).
import json, re, html as H, os
from urllib.parse import quote
REPO=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
tpl=open(f'{REPO}/brand-pages/mahj-pit.html').read()
style=re.search(r'<style.*?</style>',tpl,re.S).group(0)
E=H.escape
CDN='https://cdn.shopify.com/s/files/1/0702/9201/3250/files/'
HOME='https://birdbamtiles.com/mahjmatch'
def link(h): return 'https://birdbamtiles.com/discount/MAHJMATCH?redirect='+quote(f'/products/{h}?sacode=fdufbg&utm_source=simple-affiliate&utm_medium=affiliate',safe='')
tiles=[('the-grand-millennial-collection-mahjong-tile-set','GrandmillennialCollectionMahjongTilesBirdBamTiles.jpg','The Grandmillennial Mahjong Tile Set','Original hand-painted watercolor art laser engraved onto premium acrylic tiles, with a nostalgic, grandmillennial look. Pre-order, shipping end of December. $450.'),
('the-heritage-collection-mahjong-tile-set','HeritageCollectionMahjongTilesBirdBamTiles06.jpg','The Heritage Mahjong Tile Set','Watercolor art inspired by mahjong&rsquo;s Chinese origins, laser engraved onto premium acrylic tiles. Pre-order, shipping end of December. $450.'),
('sweet-carolina-mahjong-set','Sweet_Carolina_American_Mahjong_Tiles.jpg','The Sweet Carolina Collection Tile Set','Hydrangeas, Carolina pines, coastal blues and mountain greens in hand-painted watercolor on acrylic tiles. $400.')]
mats=[('the-grandmillennial-collection-mahjong-mat','Grandmillennial_Mahjong_Mat_Bird_Bam_Tiles.jpg','The Grandmillennial Mahjong Mat','Chinoiserie pagodas, garden topiaries and layered prints. Made to pair with the Grandmillennial tiles. 33&quot; neoprene, stitched border. $90.'),
('the-heritage-collection-mahjong-mat','Heritage_Collection_Mahjong_Mat_Bird_Bam_Tiles.png','The Heritage Mahjong Mat','Soft pinks and garden greens: blossoming branches, songbirds, a paper lantern and a key-fret border. Pairs with the Heritage tiles. 33&quot; neoprene. $90.'),
('sweet-carolina-mahjong-mat','Sweet_Carolina_Mahjong_Mat.png','Sweet Carolina Mahjong Mat','Hydrangeas and white picket fences, with play instructions along the edges. Pairs with the Sweet Carolina tiles. 33&quot; neoprene. $90.'),
('the-garden-party-mahjong-mat','GardenPartyMahjongMatBirdBamTiles.jpg','Garden Party Mahjong Mat','Soft sage and garden florals, made to go with any tile set. 33&quot; neoprene, stitched border. Pre-order. $90.'),
('blue-and-white-mahjong-mat','TheCottageBlueandWhiteMahjongMatBirdBamTiles_39f216c3-a588-4d3e-a7e7-05546fb44dd5.jpg','The Cottage Mahjong Mat','Powder blue and white stripes, a scalloped frame and leaf sprigs in each corner. 33&quot; neoprene. Pre-order. $90.')]
acc=[('pink-acrylic-scalloped-racks-pushers-set-of-4','PinkScallopedAcrylicRacksandPushersBirdBamTiles01.jpg','Pink Acrylic Scalloped Racks &amp; Pushers','Set of four 20&quot; bubble gum pink acrylic racks with a scalloped edge, hidden magnets and built-in pushers. $160.'),
('blue-acrylic-scalloped-racks-pushers-set-of-4','IMG_8589.jpg','Blue Acrylic Scalloped Racks &amp; Pushers','Set of four 20&quot; transparent blue scalloped acrylic racks with hidden magnets and built-in pushers. $160.'),
('clear-scalloped-acrylic-mahjong-racks','Clear_Acrylic_Scalloped_Racks.png','Clear Acrylic Scalloped Racks &amp; Pushers','Set of four 20&quot; clear scalloped acrylic racks with hidden magnets and built-in pushers. $160.'),
('pink-striped-racks-and-pushers-bag','Pink_and_White_Striped_Racks_Pushers_Bag_-02.png','Pink &amp; White Striped Racks and Pushers Bag','A striped storage and carry bag for your racks and pushers. Pre-order. $90.')]
def cards(items):
    o=''
    for h,img,n,d in items:
        o+=f'''<div class="card">
<img src="{CDN}{img}" alt="Bird Bam Tiles {H.unescape(n)}" loading="lazy">
<div class="in">
<h3>{n}</h3>
<p>{d}</p>
<a class="go" href="{link(h)}" target="_blank" rel="sponsored noopener">Shop it &rarr;</a>
</div>
</div>
'''
    return o
faq=[("Is there a Bird Bam Tiles discount code?","Yes. Use code MAHJMATCH at checkout on birdbamtiles.com for 10% off."),
("Is Bird Bam Tiles the same as Bam Bird Boutique or Bird & Bamboo?","No. Bird Bam Tiles (birdbamtiles.com), Bam Bird Boutique and Bird & Bamboo are three separate mahjong brands, each with its own page and code here."),
("What tile sets does Bird Bam Tiles make?","The Grandmillennial, Heritage and Sweet Carolina collections: original hand-painted watercolor art laser engraved onto premium acrylic American mahjong tiles."),
("Do Bird Bam Tiles mats match their tile sets?","Yes. Each collection has a matching 33-inch neoprene mat with a stitched border, and the Garden Party and Cottage mats are made to go with any set."),
("Can I combine the code with other offers?","Most shops allow one discount code per order, so the code usually can't be combined with a sale or another code.")]
faqh=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>\n' for q,a in faq)
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
btn=f'<a class="btn" href="{HOME}" target="_blank" rel="sponsored noopener">Visit Bird Bam Tiles</a>'
body=f'''{style}
<div class="mmbg">
<div class="hero">
<img src="{CDN}GrandMillennialMahjongTilesMatandRacks.jpg" style="object-position:50% 50%" alt="Bird Bam Tiles Grandmillennial mahjong tiles, mat and racks">
<div class="hero-txt">
<p class="eyebrow">Brand guide</p>
<h1>Bird Bam Tiles</h1>
<p class="dek">Hand-painted watercolor American mahjong tiles, matching mats and scalloped acrylic racks. Plus, my Bird Bam Tiles discount code for readers.</p>
</div>
</div>
<div class="perk perk-top" style="margin:22px 0 4px">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> for 10% off at Bird Bam Tiles.</p>
{btn}
</div>
<section>
<h2>About Bird Bam Tiles</h2>
<div class="note">
<p>Bird Bam Tiles makes premium American mahjong sets from original hand-painted watercolor artwork, laser engraved onto acrylic tiles. Each collection has a story: the Grandmillennial set leans nostalgic, the Heritage set draws on the game&rsquo;s Chinese origins, and Sweet Carolina is full of hydrangeas and Carolina pines.</p>
<p>Every set has a matching neoprene mat, and the shop also carries scalloped acrylic racks in pink, blue and clear.</p>
<p>Not to be mixed up with Bam Bird Boutique or Bird &amp; Bamboo: those are separate brands with their own codes.</p>
</div>
</section>
<section>
<h2>Bird Bam Tiles tile sets</h2>
<div class="grid">
{cards(tiles)}</div>
</section>
<section>
<h2>Bird Bam Tiles mahjong mats</h2>
<div class="grid">
{cards(mats)}</div>
</section>
<section>
<h2>Racks and accessories</h2>
<div class="grid">
{cards(acc)}</div>
</section>
<section>
<h2>Bird Bam Tiles Discount Code</h2>
<div class="perk">
<p><strong>A thank-you for Mahj Matchmaker readers:</strong> use code <span class="code">MAHJMATCH</span> for 10% off at Bird Bam Tiles. Shop through my link so the code tracks.</p>
{btn}
</div>
</section>
<section>
<h2>Questions about Bird Bam Tiles</h2>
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
open(f'{REPO}/brand-pages/bird-bam-tiles.html','w').write(body)
json.dump({"title":"Bird Bam Tiles Discount Code: MAHJMATCH | Mahj Matchmaker","url":"/bird-bam-tiles-discount-code",
 "description":"Bird Bam Tiles discount code MAHJMATCH for 10% off hand-painted watercolor mahjong tiles, matching neoprene mats and scalloped acrylic racks.",
 "status":"V1 built Dec 1 2026 by Main; publish same night."},open(f'{REPO}/brand-pages/bird-bam-tiles-seo.json','w'),indent=1,ensure_ascii=False)
print('ok',len(body))
