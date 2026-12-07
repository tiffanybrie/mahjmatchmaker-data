#!/usr/bin/env python3
"""/faq rewrite, post Fable optimization (Dec 7 2026). ONE source of truth for the page copy and the FAQPage schema.
Run: python3 site/livepatch/faq-dec07/build_faq.py  -> writes faq-block.html (Squarespace code block), faq-schema.json, preview/index.html
NOTHING here publishes. No dates in the page copy (CLAUDE.md: no dates outside the code pages)."""
import json, html, os, re
B = 'https://www.mahjmatchmaker.com'
TITLE = 'Mahjong Mat, Rack & Discount Code FAQ | Mahj Matchmaker'
DESC = ('Answers on matching mahjong mats and racks to your tile set, mat and rack sizes, and discount code MAHJMATCH: '
        '10% off at Oh My Mahjong and 45+ mahjong brands.')
H1 = 'Mahjong mat, rack and discount code questions, answered'
INTRO = ('Mahj Matchmaker matches mahjong tile sets with the mats and racks that go with them, across brands. '
         'Our discount code is MAHJMATCH. It saves 10% at Oh My Mahjong and works at 45+ partner mahjong brands.')
def L(path, text): return f'<a href="{B}/{path}">{text}</a>'
G = [
 ('Discount code MAHJMATCH', [
  ('What is the Mahj Matchmaker discount code?',
   f'The code is MAHJMATCH. It works at 45+ partner mahjong brands, including Oh My Mahjong, Bam Bird Boutique, Miss Mahjong and My Fair Mahjong. Every brand and what the code saves there is on the {L("mahjong-discount-codes","mahjong discount codes")} page.'),
  ('Does MAHJMATCH work at Oh My Mahjong?',
   f'Yes. MAHJMATCH takes 10% off at Oh My Mahjong. The {L("oh-my-mahjong-discount-code","Oh My Mahjong discount code")} page has the details and the date the code was last verified.'),
  ('How much does MAHJMATCH save?',
   'At most partner brands it takes 10% off. A few brands have their own terms, such as a minimum order or mats only. Each brand\'s code page lists the exact offer and the date it was last verified.'),
  ('How do I use the code?',
   'Type MAHJMATCH in the discount code box at checkout. At many brands you do not need to type anything: our links carry the code into your cart.'),
  ('Does the code work during a sale?',
   f'It depends on the brand. Some brands let the code stack on a sale and some pause codes while a sale runs. When a sale is on, {L("brand-watch","Brand Watch")} says which.'),
  ('Which mahjong brands take the code?',
   f'The full list is on the {L("mahjong-discount-codes","discount codes")} page. New partner brands are added there as soon as their code is live.'),
 ]),
 ('Matching mats, racks and tiles', [
  ('How do I match a mahjong mat to my tile set?',
   f'Match by color. Look at the backs, the layers and the faces of your tiles, then choose a mat that repeats one or two of those colors. {L("find-your-match","Find Your Mat-ch")} does this for you, and the {L("mahjong-tile-matches","match albums")} show finished pairings for each tile set.'),
  ('What size is a mahjong mat?',
   'Most full-size mahjong mats are square and about 31 to 34 inches on each side. Oh My Mahjong mats are 33 x 33 inches. Travel and mini mats are smaller, around 20 to 22 inches. Measure your table before you buy.'),
  ('Will any mat work with any tile set?',
   'Yes. Mats are not made to fit one brand of tiles, so you can pair a mat from one brand with tiles from another. That is what our matches are for.'),
  ('Do I need racks and pushers for American mahjong?',
   'American mahjong is played with four racks, one for each player, and most players use pushers too. Many racks come with a pusher attached. Most racks are 18 to 20 inches long, so check the length if your tiles are oversized.'),
  ('How many tiles are in an American mahjong set?',
   'American mahjong is played with 152 tiles: 108 suit tiles, 28 winds and dragons, 8 flowers and 8 jokers. Many sets include a few extra tiles, such as spare jokers or blanks, so the box may hold more.'),
  ('Can I match a mat I already own, or one that is retired?',
   f'Yes. Find Your Mat-ch and the {L("mahjong-mats","Mat Gallery")} keep sold-out and retired mats on purpose, because many players already own them and want to match what they have.'),
 ]),
 ('Find Your Mat-ch', [
  ('What is Find Your Mat-ch?',
   f'{L("find-your-match","Find Your Mat-ch")} is our free matching tool. Start with your tile set or your mat, swipe through what matches, add racks, and save the result as a match card you can share.'),
  ('I already own a mat. Can I start there?',
   'Yes. Tap Start with a mat and swipe through the tile sets that match it, then add racks.'),
  ('How are matches chosen?',
   'By color. Each mat is measured against the colors in the tile set: the backs, the layers and the faces. Tiffany\'s own matches for a set are marked Tiffany\'s match, and you can tap Tiffany\'s picks to see only hers.'),
  ('Do I need an account?',
   'No. Sign in with your email only if you want your hearts and match cards saved on every device.'),
  ('My tile set or mat is not there. Can you add it?',
   'Partner brands\' full lines are being added all the time, and new launches go in as they come out. If yours is missing, email us the brand and the name.'),
 ]),
 ('Match albums and the Mat Gallery', [
  ('What is a match album?',
   f'A page for one tile set showing the mats and racks Tiffany matched to it, each as a match card with a link to every piece. Browse them all on the {L("mahjong-tile-matches","mahjong tile matches")} page.'),
  ('Can I request an album for my tile set?',
   f'Yes. Use the {L("request-an-album","album request")} form.'),
  ('What is the Mat Gallery?',
   f'The {L("mahjong-mats","Mat Gallery")} shows every mat in our library, sorted by color, so you can shop by the color you need.'),
  ('Do you have holiday mahjong matches?',
   f'Yes. {L("holiday-mahjong-matches","Holiday mahjong matches")} covers Christmas, Hanukkah and winter tile sets and mats.'),
 ]),
 ('About Mahj Matchmaker', [
  ('What is Mahj Matchmaker?',
   'Mahj Matchmaker matches mahjong tile sets with the mats and racks that go with them, across brands. It is built for American mahjong players who want their table to look pulled together.'),
  ('Who is behind Mahj Matchmaker?',
   'Tiffany, a designer by background who plays American mahjong. Every match album is put together by her.'),
  ('Do you sell mahjong sets or mats?',
   'No. We do not sell or ship anything. Every piece links to the brand that makes it, and you buy from the brand.'),
  ('Is Mahj Matchmaker free? How do you make money?',
   'The site, the albums and Find Your Mat-ch are free. We are an affiliate partner of the brands we feature: when you buy through our links or use code MAHJMATCH, the brand pays us a small commission. It costs you nothing extra, and at most partner brands the code saves you money.'),
  ('How do I find out about new mahjong launches and restocks?',
   f'{L("brand-watch","Brand Watch")} lists what is launching, what is back in stock and which sales are on, across the brands we follow.'),
  ('Can I share a photo of my table, or get in touch?',
   f'Please do. Send photos through {L("share-your-table","Share Your Table")} and we may feature them, with credit. For anything else, email mahjmatchmaker@gmail.com.'),
 ]),
]
strip = lambda s: re.sub(r'<[^>]+>', '', s)
schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for _, qs in G for q, a in qs]}
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(here + '/preview', exist_ok=True)
json.dump(schema, open(here + '/faq-schema.json', 'w'), indent=1, ensure_ascii=False)
page = f'<h1>{H1}</h1>\n<p class="mmfaq-intro">{INTRO}</p>\n' + ''.join(
    f'<h2>{g}</h2>\n' + ''.join(f'<h3>{html.escape(q)}</h3>\n<p>{a}</p>\n' for q, a in qs) for g, qs in G)
block = f'<div class="mmfaq">\n{page}</div>\n<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n'
open(here + '/faq-block.html', 'w').write(block)
n = sum(len(qs) for _, qs in G); links = sorted(set(re.findall(r'href="([^"]+)"', page)))
assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))
assert 'Dapper' not in block and not re.search(r'20\d\d|January|February|March|April|May |June|July|August|September|October|November|December', strip(page))
changes = [
 ('Title', f'{TITLE} ({len(TITLE)} characters). The draft title ran to 76 and would be cut off in results. This one leads with what people search: mat, rack, discount code.'),
 ('Search description', f'{DESC} ({len(DESC)} characters, fits without being cut). Names the code, the 10%, and Oh My Mahjong.'),
 ('Page heading', f'"{H1}" replaces "Questions, answered", which tells Google nothing. A two-sentence opener under it states what the site is and the code in plain words.'),
 ('Order', 'Discount code first, then the matching questions, then the tool, then albums, then About. The draft opened with five About questions before the code appeared.'),
 ('New questions people search', 'Does MAHJMATCH work at Oh My Mahjong? · How do I match a mahjong mat to my tile set? · What size is a mahjong mat? · Will any mat work with any tile set? · Do I need racks and pushers? · How many tiles are in an American mahjong set? · Can I match a mat I already own, or one that is retired?'),
 ('Facts checked', 'Mat size: Oh My Mahjong lists its full-size mats at 33 x 33 inches (its own product pages and three retailers); other brands list 31.5 to 33.5 inches; mini mats 20 to 22. Racks: brands list 18, 18.5, 19 and 20 inches. Tiles: 152 in American mahjong (108 suits, 28 winds and dragons, 8 flowers, 8 jokers). Partner brands: 47 code pages are live today, so "45+" is safe.'),
 ('Internal links', f'{len(links)} pages linked, all checked live: adds the Oh My Mahjong code page and the tile matches page, which the draft never linked.'),
 ('Merged or cut', '"Is it free?" and "How do you make money?" are one question. "Share a photo" and "How do I reach you?" are one. "Requesters are the first to hear" is cut until album emails go out. "Why do I see sold-out mats?" became the retired-mat question. The Dapper question stays out.'),
 ('Wording', 'American spelling (color). No dates anywhere on the page. "Discount code" throughout, never coupon or promo.'),
 ('Schema', f'FAQPage data for all {n} questions, built from the same text as the page so the two can never disagree. Honest note: Google rarely shows FAQ drop-downs for sites like ours now; the data is there so Google and its AI Overview can read each question and answer cleanly.'),
]
asks = [
 '"Who is behind Mahj Matchmaker?" I wrote "a designer by background who plays American mahjong". The earlier draft said "certified Oh My Mahjong instructor", which I could not confirm. Give me the wording you want.',
 '"How are matches chosen?" still avoids saying whether your picks lead the deck, because the app and your rule disagree today.',
 'Yes to publish this version (page + title + description + hidden FAQ data).',
]
css = '''body{font:17px/1.55 -apple-system,Segoe UI,Roboto,sans-serif;color:#2b2b2b;margin:0;background:#faf7f5}
.wrap{max-width:760px;margin:0 auto;padding:18px}.tag{display:inline-block;background:#c2185b;color:#fff;font-weight:700;padding:5px 12px;border-radius:20px;font-size:14px}
.box{background:#fff;border:1px solid #ead9df;border-radius:12px;padding:16px 18px;margin:16px 0}.box h2{margin:.2em 0 .5em;font-size:20px}
.serp{font-family:arial,sans-serif}.serp .t{color:#1a0dab;font-size:19px}.serp .u{color:#4d5156;font-size:13px}.serp .d{color:#4d5156;font-size:14px}
.page h1{font-size:26px;line-height:1.25}.page h2{font-size:21px;border-top:2px solid #f1dfe6;padding-top:14px;margin-top:26px}.page h3{font-size:17px;margin:16px 0 4px}.page p{margin:0 0 8px}
a{color:#c2185b}li{margin-bottom:8px}details{margin-top:8px}pre{white-space:pre-wrap;word-break:break-word;font-size:12px;background:#f6f1ee;padding:10px;border-radius:8px}'''
prev = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FAQ page: Post Fable optimization (draft)</title><style>{css}</style></head><body><div class="wrap">
<span class="tag">Post Fable optimization</span>
<p><b>Draft for Tiffany. Nothing is published.</b> This replaces the earlier FAQ draft; the version to approve is this one. {n} questions in {len(G)} groups.</p>
<div class="box"><h2>Need from you ({len(asks)})</h2><ol>{''.join(f'<li>{html.escape(a)}</li>' for a in asks)}</ol></div>
<div class="box serp"><h2 style="font-family:inherit">How it would look in Google</h2><div class="u">www.mahjmatchmaker.com › faq</div><div class="t">{html.escape(TITLE)}</div><div class="d">{html.escape(DESC)}</div></div>
<div class="box page"><h2 style="border:0;padding:0;margin:0 0 6px;font-size:14px;color:#888;text-transform:uppercase;letter-spacing:.04em">The page</h2>{page}</div>
<div class="box"><h2>What changed from the first draft</h2><ul>{''.join(f'<li><b>{html.escape(k)}:</b> {html.escape(v)}</li>' for k, v in changes)}</ul></div>
<div class="box"><h2>Hidden FAQ data for Google</h2><p>{n} questions, same words as the page.</p><details><summary>Show the data</summary><pre>{html.escape(json.dumps(schema, indent=1, ensure_ascii=False))}</pre></details></div>
</div></body></html>'''
open(here + '/preview/index.html', 'w').write(prev)
print('questions', n, '| title', len(TITLE), '| desc', len(DESC), '| links', len(links)); print('\n'.join(links))
