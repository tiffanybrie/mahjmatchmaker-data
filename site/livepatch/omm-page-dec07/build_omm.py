#!/usr/bin/env python3
"""Oh My Mahjong code page, Dec 7 2026 save. Usage: build_omm.py <block-in.html> <block-out.html> <YYYY-MM-DD>
Every swap must match exactly once, or the build stops. Nothing here writes to the site."""
import sys, re, json, datetime, html
src, out, day = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()
d = datetime.date.fromisoformat(day)
LONG = f"{d.strftime('%B')} {d.day}, {d.year}"      # December 7, 2026
SHORT = f"{d.strftime('%b')} {d.day}, {d.year}"     # Dec 7, 2026
def swap(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)
GO = 'https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2F'
A = 'target="_blank" rel="sponsored noopener"'
G1 = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@ae02d66a4404ebec83cae6b54b019aee4a1dc0a9/assets/mats/gallery/oh-my-mahjong--'
G2 = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@1068a7adae9fc6f08a44df5e6784290fb326ad07/assets/mats/gallery/oh-my-mahjong--'

# ---- 1. THE DATES (on-page spots; the SEO description is set in page settings) ----
m = re.search(r'verified <time datetime="(\d{4}-\d\d-\d\d)">([A-Z][a-z]+ \d{1,2}, \d{4})</time>', s); assert m
old_iso, old_long = m.group(1), m.group(2)
od = datetime.date.fromisoformat(old_iso); old_short = f"{od.strftime('%b')} {od.day}, {od.year}"
swap(f'verified <time datetime="{old_iso}">{old_long}</time>', f'verified <time datetime="{day}">{LONG}</time>')
swap(f'"dateModified":"{old_iso}"', f'"dateModified":"{day}"')
Q1_OLD_TAIL = "It saves 10% on eligible Oh My Mahjong products. If it doesn&rsquo;t apply, the item may be excluded or already on sale."
Q1_NEW_TAIL = "It saves 10% on eligible Oh My Mahjong products. It works on tile sets, mats, racks and bags, including starter kits. It does not apply to sample tile packs, NMJL cards or monogramming."
swap(f"The Oh My Mahjong discount code is MAHJMATCH, verified {old_short}. {Q1_OLD_TAIL}", f"The Oh My Mahjong discount code is MAHJMATCH, verified {SHORT}. {Q1_NEW_TAIL}")
swap(f"The Oh My Mahjong discount code is MAHJMATCH, verified {old_short}. " + html.unescape(Q1_OLD_TAIL).replace('’', "'"),
     f"The Oh My Mahjong discount code is MAHJMATCH, verified {SHORT}. {Q1_NEW_TAIL}")

# ---- 2. small fixes ----
swap('opens with my colour card', 'opens with my color card')
swap('and you can still carry a rolled mat in a tube or canvas bag. Where a bag like that', 'and you can still carry a rolled mat in a tube or canvas bag. The <a href="https://maisonmahj.com/products/the-house-tote" target="_blank" rel="sponsored noopener">Maison Mahj House Tote</a> is a similar option. Where a bag like that')
swap('storage bags: non-Oh My Mahjong styles are easy to find on Amazon, and many Oh My Mahjong styles go for much less', 'storage bags: many Oh My Mahjong styles go for much less')
# needs the new /faq published first (her yes Dec 7 6:04am): its "What is a match album?" answer carries this id
swap('<p>I&rsquo;ve made a match album for every Oh My Mahjong tile set, including', '<p>I&rsquo;ve made <a href="/faq#what-is-a-match-album">a match album</a> for every Oh My Mahjong tile set, including')
swap('Oh My Mahjong&rsquo;s long mat bags are well made', 'Oh My Mahjong&rsquo;s <a href="https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fcollections%2Fmat-storage-bags" target="_blank" rel="sponsored noopener">long mat storage bags</a> are well made')
# albums: brand name in every alt (image search), and a tighter grid so the FAQ comes sooner
_n = len(re.findall(r' mahjong tiles with matching mats and racks" loading="lazy" width="300" height="375"', s)); assert _n == 41, _n
s = re.sub(r'alt="([^"]+) mahjong tiles with matching mats and racks"', r'alt="Oh My Mahjong \1 mahjong tiles with matching mats and racks: match album"', s)
swap('opens with my color card. Tap a set to see its matches.</p><div class="tiles">', 'opens with my color card. Tap a set to see its matches.</p><div class="tiles albums">')
swap('My verdict: love the tile cubes, mixed feelings on mat totes.', 'My verdict: love the zippered tile bags, mixed feelings on mat totes.')
SB = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@f7ec6fa1aa56396ad6442bfbccab4c781d37a3ef/assets/brand-pages/omm/'
BAGS = [('Cognac','cognac'),('Olive','olive'),('Mint','mint'),('Coral','coral'),('Lavender','lavender')]
BAGROW = ('<h4 id="favorite-bags">My favorite Oh My Mahjong tile bags</h4>\n<div class="tiles mats swipe bags">\n' + '\n'.join(
    f'<div><a href="https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2F{h}-tile-storage-bag" target="_blank" rel="sponsored noopener"><img src="{SB}omm-{h}-tile-bag.webp" alt="Oh My Mahjong {n} zippered tile storage bag" loading="lazy" width="640" height="640"><span>{n}</span></a></div>'
    for n, h in BAGS) + '\n</div>\n')
TB2 = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@d42d39ea5412cfcc6186b218e152103a59b5a701/assets/brand-pages/omm/'
BBB = 'https://www.bambirdboutique.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fclassic-tote%3Fsca_ref%3D10069575.cf1ZUJEgbaOpCDgy'
MB = [('Oh My Mahjong Mat Storage Bag','https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fcollections%2Fmat-storage-bags','https://cdn.shopify.com/s/files/1/0680/9639/3500/files/taupe-mat-storage-bag-7520609.jpg?width=700','Oh My Mahjong long mat storage bag holding rolled mahjong mats'),
      ('Tigre de Tart&aacute;n Field Bag','https://tigredetartan.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fquick-ship-the-mahjong-field-bag%3Fsca_ref%3D11798386.tvil8GTGTp6s2','https://cdn.shopify.com/s/files/1/0567/2566/7876/files/IMG_4670.heic?width=700','Tigre de Tart&aacute;n Field Bag for mahjong mats'),
      ('Bam Bird Classic Tote, mat across the top',BBB,TB2+'bam-bird-classic-tote-with-mat.webp','Bam Bird Boutique Classic Tote with a rolled mahjong mat in a tube secured across the top of the bag'),
      ('Bam Bird Classic Tote, monogrammed',BBB,TB2+'bam-bird-classic-tote-monogrammed.webp','Bam Bird Boutique Classic Tote in caramel with monogram and silk twilly scarf'),
      ('Maison Mahj House Tote','https://maisonmahj.com/products/the-house-tote',TB2+'maison-mahj-house-tote.webp','Maison Mahj House Tote mahjong bag')]
MBROW = ('<h4 id="mat-bags">The mat bags I mention</h4>\n<div class="tiles mats swipe">\n' + '\n'.join(
    f'<div><a href="{h}" target="_blank" rel="sponsored noopener"><img src="{i}" alt="{alt}" loading="lazy"><span>{n}</span></a></div>' for n, h, i, alt in MB) + '\n</div>\n')
swap('re a practical choice.</li>\n</ul>\n<p>If you&rsquo;re a casual player', 're a practical choice.</li>\n</ul>\n' + MBROW + '<p>If you&rsquo;re a casual player')
swap('and I own all of them.</p>', 'and I own all of them.</p>\n' + BAGROW)
swap('mats and racks by colour', 'mats and racks by color')
swap('41 albums and 1,076 mat matches so far', '40+ albums and 1,500+ mat matches so far')
swap('along with the <a href="https://www.ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fcollections%2Floveshackfancy-x-omm" target="_blank" rel="sponsored noopener">LoveShackFancy collab</a>.',
     'along with <a href="https://ohmymahjong.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fsadie-jane-mahjong-tiles" target="_blank" rel="sponsored noopener">Sadie Jane</a>.')
swap('.mmbg .tiles small a{color:var(--rose);font-weight:600}',
     '.mmbg .tiles small a{color:var(--rose);font-weight:600}\n.mmbg .tiles.mats img{aspect-ratio:1/1}\n.mmbg .lead{font-size:1.05em;margin:18px 0 0}\n.mmbg .newlist{margin:0;padding-left:1.2em}.mmbg .newlist li{margin:0 0 6px}\n.mmbg .tiles.swipe{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;padding:2px 2px 12px;margin:0 0 6px}.mmbg .tiles.swipe>div{flex:0 0 42%;max-width:210px;scroll-snap-align:start}\n@media(min-width:768px){.mmbg .tiles.swipe{overflow:visible}.mmbg .tiles.swipe>div{flex:1 1 0;max-width:none;min-width:0}.mmbg .tiles.swipe.wrap5{flex-wrap:wrap;justify-content:center}.mmbg .tiles.swipe.wrap5>div{flex:0 0 calc((100% - 56px)/5)}}\n.mmbg .zoom{display:none;position:fixed;inset:0;z-index:99999;background:rgba(20,28,40,.88);align-items:center;justify-content:center;flex-direction:column;padding:16px;text-decoration:none}.mmbg .zoom:target{display:flex}.mmbg .zoom img{max-width:min(92vw,640px);max-height:80vh;width:auto;height:auto;border-radius:14px}.mmbg .zoom span{color:#fff;font-weight:600;margin-top:12px;text-align:center}.mmbg .tiles .zin{cursor:zoom-in}.mmbg .tiles.mats.bags img{border-radius:0;object-fit:contain;aspect-ratio:3/2}.mmbg .tiles.albums{grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}.mmbg .tiles.albums span{font-size:.82em}@media(max-width:700px){.mmbg .tiles.albums{grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}}.mmbg #retired-favorites{scroll-margin-top:150px}\n.mmbg h4{font-size:1.08em;margin:24px 0 8px}')

# ---- 3. new pieces ----
AUTH = ('<p class="lead">I&rsquo;ve matched every Oh My Mahjong tile set ever made, current and retired: <a href="#albums">40+ match albums</a> and 1,500+ mat matches. '
        'Every Oh My Mahjong mat ever made is in my <a href="/mahjong-mats">Mat Gallery</a> and in <a href="/find-your-match">Find Your Mat-ch</a>.</p>')
def L(handle, text): return f'<a href="{GO}{handle}" {A}>{text}</a>'
NEW = ('<section id="new"><h2>New or restocked at Oh My Mahjong</h2>'
       '<p>The latest arrivals at Oh My Mahjong. Code <strong>MAHJMATCH</strong> takes 10% off all of them.</p>'
       '<ul class="newlist">'
       f'<li><strong>Tile sets:</strong> {L("oasis-mahjong-tiles","Oasis")}, {L("beaumont-mahjong-tiles","Beaumont")} (<a href="/beaumont-mahjong-tile-matches">see the matches</a>) and {L("sadie-jane-mahjong-tiles","Sadie Jane")} (<a href="/sadie-jane-mahjong-tile-matches">see the matches</a>)</li>'
       f'<li><strong>Mats:</strong> {L("envolee-mat-in-tube","Envol&eacute;e")}, {L("plume-and-bloom-mat-in-tube","Plume and Bloom")}, {L("flor-de-oro-mat-in-tube","Flor de Oro")}, {L("lily-mat-in-tube-copy","Alys")}, {L("eloise-mat-in-tube","Eloise")}, {L("starling-mat-in-tube","Starling")} and {L("serendipity-mat-in-tube","Serendipity")}</li>'
       f'<li><strong>Racks:</strong> {L("clear-acrylic-rack-and-pusher-set","Clear Acrylic Rack &amp; Pushers Set")}</li>'
       '</ul></section>')
def mat(name, img, href, ext=True):
    a = f'<a href="{href}" {A}>' if ext else f'<a href="{href}">'
    return f'<div>{a}<img src="{img}" alt="Oh My Mahjong {name} mahjong mat" loading="lazy" width="640" height="640"><span>{name}</span></a></div>'
def zmat(name, img, f):
    return f'<div><a class="zin" href="#zoom-{f}"><img src="{img}" alt="Oh My Mahjong {name} mahjong mat (retired)" loading="lazy" width="640" height="640"><span>{name}</span></a></div>'
CUR = [('Jade','jade','jade-mat-in-tube',G1),('Heron','heron','heron-mat-in-tube',G1),('Starling','starling','starling-mat-in-tube',G2),
       ('Larkspur','larkspur','larkspur-mat-in-tube',G1),('Vivienne','vivienne','vivienne-mat-in-tube',G1),('Lotus Cove','lotus-cove','lotus-cove-mat-in-tube',G2)]
RET = [('Spring Fling','spring-fling-retired'),('Goldie','goldie-retired'),('Capri','capri-retired'),('Camellia','camellia-retired'),('Enchanted','enchanted-retired'),
       ('Mirage','mirage-retired'),('Darjeeling','darjeeling'),('Dapper','dapper-2'),('Cognac Vegan Leather','cognac')]
MATS = ('<h4 id="favorite-mats">My favorite current Oh My Mahjong mats</h4>\n'
        '<p>As for mats, don&rsquo;t ask. It&rsquo;s like picking a favorite child. OK, you asked, so I&rsquo;ll try, but know that my love of OMM mats runs deep, and new favorites make their way into my life <s>sometimes</s> often.</p>\n'
        '<div class="tiles mats swipe">\n' + '\n'.join(mat(n, f'{g}{f}.webp', GO + h) for n, f, h, g in CUR) + '\n</div>\n'
        '<h4>My favorite retired Oh My Mahjong mats</h4>\n'
        '<p>I&rsquo;ve been an Oh My Mahjong fan for a while, and I have many retired favorites as well, including Spring Fling, Goldie, Capri, Camellia, Enchanted, Mirage, Darjeeling, Dapper and Cognac.</p>\n'
        '<div class="tiles mats swipe wrap5" id="retired-favorites">\n' + '\n'.join(zmat(n, f'{G1}{f}.webp', f) for n, f in RET) + '\n</div>\n'
        + ''.join(f'<a class="zoom" id="zoom-{f}" href="#retired-favorites" aria-label="Close larger view"><img src="{G1}{f}.webp" alt="Oh My Mahjong {n} mahjong mat (retired), larger view" loading="lazy" width="640" height="640"><span>{n} (retired) &middot; tap to close</span></a>' for n, f in RET) + '\n')
RETIRED = ('<section id="retired-mats"><h2>Have a retired Oh My Mahjong mat?</h2>'
           '<p>Every Oh My Mahjong mat ever made, retired ones included, has a home on Mahj Matchmaker:</p>'
           '<ul>'
           '<li><strong>In my match albums.</strong> Retired mats sit right beside current ones in my <a href="#albums">Oh My Mahjong match albums</a>.</li>'
           '<li><strong>In the Mat Gallery.</strong> Search any retired mat by name in the <a href="/mahjong-mats">Mat Gallery</a>, then tap it to see all of its match cards in one place.</li>'
           '<li><strong>In Find Your Mat-ch.</strong> Every retired Oh My Mahjong mat is in <a href="/find-your-match">Find Your Mat-ch</a>, so you can match it yourself. Oh My Mahjong&rsquo;s Build Your Set tool shows what&rsquo;s in stock today; Find Your Mat-ch picks up from there with every Oh My Mahjong mat and tile set ever made, retired ones included.</li>'
           '</ul>'
           '<p><strong>Looking to buy one?</strong> Retired mats often come up for sale in my <a href="https://www.facebook.com/groups/mahjmatchmaker" target="_blank" rel="noopener">Mahj Matchmaker Facebook group</a>, which is a buy-and-sell group too.</p>'
           '</section>')
FAQ_NEW = [
 ('Is there a 20% off code for Oh My Mahjong?',
  'Not a public one. The 20% codes that show up in searches, MONROE20 and MJTI, do not work: I tested MONROE20 at checkout myself, and MJTI was discontinued. The standard discount with a partner code at Oh My Mahjong is 10%, and MAHJMATCH is a working 10% code. Oh My Mahjong does run its own sales from time to time, and those can be bigger.'),
 ('Does the Oh My Mahjong discount code work on starter kits?',
  'Yes. MAHJMATCH takes 10% off Oh My Mahjong starter kits in every size, including the Ultimate Starter Kit. I&rsquo;ve tested it at checkout. Lists that say starter kits are excluded are out of date.'),
 ('Does MAHJMATCH work on a first order at Oh My Mahjong?',
  'Yes. MAHJMATCH works on your first Oh My Mahjong order and on every order after it. It is not a first-order-only code.'),
 ('Can I use MAHJMATCH with Oh My Rewards points?',
  'Yes. MAHJMATCH stacks with Oh My Rewards points, so you can use the code and your points on the same order.'),
]
FAQ_END = [
 ('Are there any alternatives to Oh My Mahjong you recommend?',
  'Oh My Mahjong used to have a sister company, Mahjong Co., that offered a similar Oh My Mahjong look at a lower price. Mahjong Co. is no longer open, so I&rsquo;m unable to recommend it. However, <a href="/virora-mahjong-discount-code">Virora Mahjong</a>, which is not affiliated with Oh My Mahjong, has a similar four-layer tile look and similarly sized tiles, in beautiful colorways at a lower price point. You can find my Virora discount code on my <a href="/virora-mahjong-discount-code">Virora Mahjong discount code page</a>.'),
]

# ---- 4. take the page apart by section and put it back in the approved order ----
i = s.index('<div class="mmbg">'); head, body = s[:i], s[i:]
secs = re.findall(r'<section\b.*?</section>', body, re.S)
assert len(secs) == 9, len(secs)
key = lambda t: re.search(r'<h2>(.*?)</h2>', t).group(1)
S = {key(t): t for t in secs}
names = ['Why Oh My Mahjong is special to me','My favorite Oh My Mahjong tiles','My favorite Oh My Mahjong mats','My Oh My Mahjong tile set albums (41)',
         'Is Oh My Mahjong worth the money? My honest breakdown','Where Oh My Mahjong shows up on Mahj Matchmaker','Shop Oh My Mahjong','Questions about Oh My Mahjong','More brands I love']
assert list(S) == names, list(S)
first, last = body.index(secs[0]), body.index(secs[-1]) + len(secs[-1])
top, tail = body[:first], body[last:]
between = body[first:last]
for t in secs: between = between.replace(t, '', 1)
assert between.strip() == '', repr(between[:200])
assert top.rstrip().endswith('Visit Oh My Mahjong</a></div>'), top[-120:]
# FAQ: add the four new questions right after the first one (visible + hidden data)
faq = S['Questions about Oh My Mahjong']
first_q_end = faq.index('</details>') + len('</details>')
faq = faq[:first_q_end] + '\n' + '\n'.join(f'\n<details><summary>{q}</summary>\n<p>{a}</p>\n</details>' for q, a in FAQ_NEW) + faq[first_q_end:]
last_q_end = faq.rindex('</details>') + len('</details>')
faq = faq[:last_q_end] + ''.join(f'\n\n<details><summary>{q}</summary>\n<p>{a}</p>\n</details>' for q, a in FAQ_END) + faq[last_q_end:]
# review: Mahjong Co. note leaves (now an FAQ); favorite tiles and mats move inside as swipe rows
rev = S[names[4]]
mc = re.search(r'<li><strong>A note on Mahjong Co\.:</strong>.*?</li>\n?', rev, re.S); assert mc and 'Virora' in mc.group(0)
rev = rev[:mc.start()] + rev[mc.end():]; assert 'Mahjong Co.' not in rev
t = S[names[1]]
t_intro = re.search(r'<p>It&rsquo;s hard for me.*?</p>', t, re.S).group(0)
t_out = re.search(r'<p>I also love Willow.*?</p>', t, re.S).group(0)
cards = re.findall(r'<div><a href=.*?</small></div>', t); assert len(cards) == 8
pearl = [c for c in cards if '<span>Pearlescent</span>' in c]; cur_t = [c for c in cards if c not in pearl]; assert len(pearl) == 1
TB = 'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@%s/assets/tiles/album/%s.jpg'
C9, CA = '9dd3b3c9393879c3307b02f84abee309312473bc', 'ae02d66a4404ebec83cae6b54b019aee4a1dc0a9'
def rt(name, slug, img): return (f'<div><a href="/{slug}-mahjong-tile-matches"><img src="{img}" alt="Oh My Mahjong {name} mahjong tiles (retired)" loading="lazy"><span>{name}</span></a>'
                                 f'<small><a href="/{slug}-mahjong-tile-matches">See the matches</a></small></div>')
pimg = re.search(r'<img src="([^"]+)"', pearl[0]).group(1)
ret_t = [rt('Pearlescent', 'pearlescent', pimg)] + [rt(n, sl, TB % (c, sl)) for n, sl, c in
         (('Limoncello', 'limoncello', C9), ('Birdie', 'birdie', C9), ('Dandy', 'dandy', C9), ('Luminaire', 'luminaire', CA), ('Jasmine', 'jasmine', CA))]
TILES = ('<h4 id="favorite-tiles">My favorite current Oh My Mahjong tiles</h4>\n' + t_intro + '\n<div class="tiles swipe">\n' + '\n'.join(cur_t) + '\n</div>\n' + t_out + '\n'
         '<h4>My favorite retired Oh My Mahjong tiles</h4>\n<div class="tiles swipe">\n' + '\n'.join(ret_t) + '\n</div>\n')
for mark, frag in (('<h3>2. Oh My Mahjong mats</h3>', TILES), ('<h3>3. Oh My Mahjong racks</h3>', MATS)):
    assert rev.count(mark) == 1; rev = rev.replace(mark, frag + '\n' + mark)
new_body = top.rstrip() + '\n' + AUTH + '\n' + '\n\n'.join([NEW, S[names[0]], rev, S[names[3]], RETIRED, S[names[5]], S[names[6]], faq, S[names[8]]]) + tail
s = head + new_body
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S); data = json.loads(m.group(1))
fq = [g for g in data['@graph'] if g['@type'] == 'FAQPage'][0]['mainEntity']
plain = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\u2019', "'")
mk = lambda q, a: {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
fq[1:1] = [mk(q, a) for q, a in FAQ_NEW]; fq.extend(mk(q, a) for q, a in FAQ_END)
s = s[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]

# ---- 5. checks ----
vis = re.findall(r'<summary>(.*?)</summary>', s); hid = [x['name'] for x in fq]
assert [plain(v) for v in vis] == hid and len(hid) == 12, (len(vis), len(hid))
assert s.count(LONG) == 1 and s.count(SHORT) == 2 and s.count(f'"{day}"') == 2 and old_long not in s and old_short not in s and old_iso not in s
assert 'TEACHMAHJ' not in s and 'colour' not in s and s.count('<h1>') == 1
assert s.count('<section') == s.count('</section>') == 9
for w in ('2026',):  # the only year mentions allowed are the dated spots
    assert s.count(w) == 5, s.count(w)
open(out, 'w', encoding='utf-8').write(s)
DESC = f"Oh My Mahjong discount code: MAHJMATCH for 10% off, verified {LONG}. From a certified Oh My Mahjong instructor, with 1,500+ mat matches across 40+ OMM tile albums."
print('OK', len(s), 'chars;', 'SEO description', len(DESC), 'chars:'); print(DESC)
