import json, re, html as H
E_=H.escape
tpl=open('brand-pages/spools.html',encoding='utf8').read()
style=re.search(r'<style.*?</style>',tpl,re.S).group(0)
DATE_L="December 14, 2026"; DATE_S="Dec 14, 2026"; ISO="2026-12-14"
MORE='''<section>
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
<p class="small">Mahj Matchmaker may earn a commission when you shop through these links, at no extra cost to you. Thank you for supporting the tile match mock-ups and inspiration I share with the community.</p>'''
def page(brand,perk_html,btn_url,btn_txt,sections,faq,desc,title,out):
    faqh=''.join(f'<details><summary>{E_(q)}</summary><p>{E_(a)}</p></details>\n' for q,a in faq)
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","dateModified":ISO,"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)
    body=f'''{style}
<div class="mmbg">
<p class="eyebrow">Brand guide</p>
<h1>{E_(brand)} Discount Code</h1>
<div class="perk perk-top" style="margin:22px 0 4px">
<p style="margin-bottom:14px">{perk_html}</p>
<a class="btn" href="{btn_url}" target="_blank" rel="sponsored noopener">{btn_txt}</a>
</div>
{sections}
<section>
<h2>{E_(brand)} Discount Code FAQ</h2>
{faqh}</section>
{MORE}
</div>
<script type="application/ld+json">{ld}</script>
'''
    open(f'brand-pages/{out}.html','w',encoding='utf8').write(body)
    json.dump({"title":title,"description":desc},open(f'brand-pages/{out}-seo.json','w'),indent=1,ensure_ascii=False)
    print(out,len(body))

# I LOVE MAHJ (copy kept from the live page, Dec 14)
ilm_link="https://www.ilovemahj.com/register?promo=MAHJMATCH"
page("I Love Mahj",
 f'&#10003; <strong>I Love Mahj discount code:</strong> <span class="code">MAHJMATCH</span> for the Mahj Matchmaker partner offer, verified <time datetime="{ISO}">{DATE_L}</time>. Use it when you sign up for I Love Mahj, the online American Mah Jongg platform.',
 ilm_link,"Join I Love Mahj",
 f'''<section>
<h2>About I Love Mahj</h2>
<div class="note"><p>I Love Mahj is an online American Mah Jongg platform where you can play with friends or intelligent bots, build your skills with exercises and tutorials, and organize in-person games for your group. It also has a shop with mahjong sets, cards and accessories.</p></div>
</section>
<section>
<h2>How to Use Your I Love Mahj Promo Code</h2>
<ol>
<li>Click the button above to open the I Love Mahj sign-up page.</li>
<li>Our link fills in promo code <span class="code">MAHJMATCH</span> for you. If it&rsquo;s blank, click &ldquo;Have a promo code?&rdquo; and type it in.</li>
<li>Finish signing up to start your free trial with the Mahj Matchmaker offer applied.</li>
</ol>
</section>
<section>
<h2>What You Get With I Love Mahj</h2>
<ul>
<li>Unlimited online American Mah Jongg games with live players or bots at three skill levels, with built-in video calling</li>
<li>Practice mode, an Exercise Room and hand suggestions to sharpen your game</li>
<li>Game stats and ratings, including wins, wall games and points over time</li>
<li>An in-person game organizer with RSVPs, wait lists and automatic table assignments</li>
<li>A shop with mahjong sets, cards, accessories, tables and gifts</li>
</ul>
<div class="note"><p><strong>Mahj Matchmaker tip:</strong> I Love Mahj starts with a 2-week free trial, and no credit card is needed up front. Use the MAHJMATCH link above so the promo code is filled in for you when you sign up.</p></div>
<p><a href="/find-your-match">Find your perfect mahjong match &rarr;</a></p>
</section>''',
 [("What is the best I Love Mahj discount code?",f"Use promo code MAHJMATCH when you sign up at ILoveMahj.com, verified {DATE_S}. Our link fills it in for you, or click “Have a promo code?” on the sign-up page and enter it."),
  ("Is the I Love Mahj promo code MAHJMATCH still working?","Yes. MAHJMATCH is an exclusive Mahj Matchmaker partner code for I Love Mahj. If it doesn’t apply, reach out on Instagram @mahjmatchmaker and we’ll check it."),
  ("Can I combine the I Love Mahj coupon code with other offers?","Most shops allow one discount code per order, so MAHJMATCH usually can’t be combined with another code. It typically works on full-price items."),
  ("Does I Love Mahj have a free trial?","Yes. I Love Mahj offers a 2-week free trial with no credit card needed up front. After that it’s $6 a month or $60 a year (USD), and you can cancel anytime.")],
 f"I Love Mahj discount code MAHJMATCH, verified {DATE_L}. Use it when you sign up to play American Mah Jongg online with friends or bots. 2-week free trial, no credit card needed.",
 "I Love Mahj Discount Code: MAHJMATCH for Online Mah Jongg — Mahj Matchmaker","i-love-mahj")

# WREN MATS
IMG="https://images.squarespace-cdn.com/content/69b1d01289d0f8016ee3d508/"
picks=[("Solara","Palm Beach","79a4a2b9-d357-4bf8-bd3e-7dc1962ecef0/20-solara-mahjong-tiles-wren-mats-palm-beach-mat.jpg","solara"),
("Drake","Green Gingham","d8051dfe-60bb-4c0f-9f20-bdbd66f04ead/10-drake-mahjong-tiles-wren-mats-green-gingham-mat.jpg","drake"),
("Tortoise","Watercolor Floral","6f095999-ed55-4f3c-8358-c5484057d2b4/19-tortoise-mahjong-tiles-wren-mats-watercolor-floral-mat.jpg","tortoise"),
("Malachite","Dancing Poppies","63b9f783-aee5-470a-99e4-22080feb4dc1/04-malachite-mahjong-tiles-wren-mats-dancing-poppies-mat.jpg","malachite"),
("Heritage","Dancing Poppies","80688b15-8cb7-4765-bb1d-76cfaf065a66/33-heritage-mahjong-tiles-wren-mats-dancing-poppies-mat.jpg","heritage"),
("Willow","Dancing Poppies","26237269-281b-45ad-8c3a-b2cf4d20eb19/07-willow-mahjong-tiles-wren-mats-dancing-poppies-mat.jpg","willow")]
cards=''.join(f'''<div class="card">
<img style="aspect-ratio:auto" src="{IMG}{p}?format=750w" alt="{E_(t)} mahjong tiles on the Wren Mats {E_(m)} mat" loading="lazy">
<div class="in">
<h3>{E_(t)} + {E_(m)}</h3>
<a class="go" href="/{s}-mahjong-tile-matches">See the {E_(t)} album &rarr;</a>
</div>
</div>
''' for t,m,p,s in picks)
alb=[("Drake","drake"),("Heritage","heritage"),("Heritage 2.0","heritage-2-0"),("Jade","jade"),("Malachite","malachite"),("Solara","solara"),("Tortoise","tortoise"),("Willow","willow")]
albh=''.join(f'<a href="/{s}-mahjong-tile-matches">{E_(n)}</a>\n' for n,s in alb)
page("Wren Mats",
 f'&#10003; <strong>Wren Mats discount code:</strong> <span class="code">MAHJMATCH</span> for 10% off eligible Wren Mats mahjong mats and tiles, verified <time datetime="{ISO}">{DATE_L}</time>.',
 "https://www.wrenmats.com/","Shop Wren Mats",
 f'''<section>
<p class="eyebrow">Tiffany&rsquo;s picks</p>
<h2>My Favorite Wren Mats Picks</h2>
<p>Wren Mats are machine washable and waterproof, and their prints match a surprising number of tile sets. These are a few of my favorite Wren matches.</p>
<div class="grid">
{cards}</div>
</section>
<section>
<h2>Where Wren Mats shows up on Mahj Matchmaker</h2>
<div class="more">
{albh}</div>
</section>
<section>
<h2>About Wren Mats</h2>
<div class="note"><p>Wren Mats makes aesthetically pleasing, versatile mats that are perfect for mahjong, plus dominos, Rummikub and more. They&rsquo;re machine washable and waterproof.</p></div>
</section>
<section>
<h2>How to Use Your Wren Mats Coupon Code</h2>
<ol>
<li>Shop Wren Mats using the button above.</li>
<li>Add your favorite items to your cart.</li>
<li>At checkout, enter <span class="code">MAHJMATCH</span> in the discount code box and click Apply.</li>
<li>Your 10% discount will show up before you pay.</li>
</ol>
</section>
<section>
<h2>What You Can Buy With the Wren Mats Discount Code</h2>
<ul>
<li>Mahjong mats in a variety of designs</li>
<li>Seasonal and holiday mats</li>
<li>Mahjong tiles</li>
<li>Custom mats for clubs, fundraisers, events and tournaments</li>
</ul>
<div class="note"><p><strong>Mahj Matchmaker tip:</strong> Hosting a mahjong club, fundraiser or tournament? Wren Mats can create custom mats for your group.</p></div>
<p><a href="/find-your-match">Find your perfect mahjong match &rarr;</a></p>
</section>''',
 [("What is the best Wren Mats discount code?",f"Use code MAHJMATCH for 10% off eligible Wren Mats products, verified {DATE_S}. Enter it in the discount code box at checkout on WrenMats.com."),
  ("Is the Wren Mats promo code MAHJMATCH still working?","Yes. MAHJMATCH is an exclusive Mahj Matchmaker partner code for Wren Mats. If it doesn’t apply, the item may be excluded or already on sale. Reach out on Instagram @mahjmatchmaker and we’ll check it."),
  ("Can I combine the Wren Mats coupon code with other offers?","Most shops allow one discount code per order, so MAHJMATCH usually can’t be combined with another code. It typically works on full-price items."),
  ("Are Wren Mats machine washable?","Yes. Wren Mats are machine washable and waterproof, which makes them easy to keep clean after game night.")],
 f"Wren Mats discount code MAHJMATCH for 10% off, verified {DATE_L}. Wren Mats mahjong mats and tiles, plus my favorite Wren matches and how to use the code.",
 "Wren Mats Discount Code: 10% Off with MAHJMATCH — Mahj Matchmaker","wren-mats")
