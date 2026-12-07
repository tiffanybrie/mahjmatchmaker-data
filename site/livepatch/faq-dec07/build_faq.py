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
INTRO = ('Welcome! Mahj Matchmaker is a hub of mahjong matching resources: part styling guide, part matching tool, for pairing tile sets, mats and racks '
         'across 45+ brands. Here you will find match albums, Find Your Mat-ch, the Mat Gallery, our blog and our community. '
         'Our discount code is MAHJMATCH. It saves 10% at Oh My Mahjong and works at 45+ partner mahjong brands.')
FB = '<a href="https://www.facebook.com/groups/mahjmatchmaker">Facebook group</a>'
def L(path, text): return f'<a href="{B}/{path}">{text}</a>'
G = [
 ('Discount code MAHJMATCH', [
  ('What is the Mahj Matchmaker discount code?',
   f'The code is MAHJMATCH. It works at 45+ partner mahjong brands, including Oh My Mahjong, Bam Bird Boutique, Miss Mahjong and My Fair Mahjong. Every brand and what the code saves there is on the {L("mahjong-discount-codes","mahjong discount codes")} page.'),
  ('Does MAHJMATCH work at Oh My Mahjong?',
   f'Yes. MAHJMATCH takes 10% off at Oh My Mahjong. The {L("oh-my-mahjong-discount-code","Oh My Mahjong discount code")} page has the details and the date the code was last verified.'),
  ('How much does MAHJMATCH save?',
   'At all our partner brands the code saves you money, often a 10% discount or higher. A few brands have their own terms, such as free shipping on a tile set, a minimum order or mats only. Each brand\'s code page lists the exact offer and the date it was last verified.'),
  ('How do I use the code?',
   'Type MAHJMATCH in the discount code box at checkout. At many brands you do not need to type anything: our links carry the code into your cart.'),
  ('Does the code work during a sale?',
   f'It depends on the brand. Some brands let the code stack on a sale and some pause codes while a sale runs. When a sale is on, {L("brand-watch","Brand Watch")} says which.'),
  ('Which mahjong brands take the code?',
   f'The full list is on the {L("mahjong-discount-codes","discount codes")} page. New partner brands are added there as soon as their code is live.'),
 ]),
 ('Matching mats, racks and tiles', [
  ('How do I match a mahjong mat to my tile set?',
   f'Match by color. Look at the backs, the layers and the faces of your tiles, then choose a mat that repeats or coordinates with those colors. {L("find-your-match","Find Your Mat-ch")} does this for you by color-sampling mats, tiles and racks, and it has Tiffany\'s picks built in for every tile set she has made a match album for. Where Tiffany has not matched a set yet, its color matching suggests pairings for you. You can also filter by the colors of the mats, racks or tiles you want to match. The {L("mahjong-tile-matches","match albums")} show her finished pairings for each tile set.'),
  ('What size is a mahjong mat?',
   'Full-size mahjong mats are square. The two most common sizes are 33 x 33 inches and 31.5 x 31.5 inches. Oh My Mahjong mats are 33 x 33 inches. Travel and mini mats are smaller, around 20 to 22 inches. Measure your table before you buy.'),
  ('Will any mat work with any tile set?',
   'Yes. Mats are not made to fit one brand of tiles, so you can pair a mat from one brand with tiles from another. That is what our matches are for. The one exception is travel sets: travel mats and travel tiles are scaled down, so they work best paired with each other.'),
  ('Do I need racks and pushers for American mahjong?',
   'American mahjong is played with four racks, one for each player, and most players use pushers too. Many racks come with a pusher attached. Most racks are 18 to 20 inches long, so check the length if your tiles are oversized.'),
  ('How many tiles are in an American mahjong set?',
   'American mahjong is played with 152 tiles: 108 suit tiles, 28 winds and dragons, 8 flowers and 8 jokers. Many sets include a few extra tiles, such as spare jokers or blanks, so the box may hold more.'),
  ('Can I match a mat I already own, or one that is retired?',
   f'Yes. Find Your Mat-ch and the {L("mahjong-mats","Mat Gallery")} keep sold-out and retired mats on purpose, because many players already own them and want to match what they have.'),
 ]),
 ('Find Your Mat-ch', [
  ('What is Find Your Mat-ch?',
   f'{L("find-your-match","Find Your Mat-ch")} is our free, interactive mahjong matching tool. Start with your tile set or your mat, swipe through what matches, and add racks. Then shop each piece through its direct link, email the links to yourself, or save the result as a match card you can share. Create a free account to keep your favorite matches. Code MAHJMATCH saves you money at our partner brands.'),
  ('I already own a mat. Can I start there?',
   'Yes. Tap Start with a mat and swipe through the tile sets that match it, then add racks.'),
  ('What are Tiffany\'s picks?',
   'The pairings Tiffany chose herself for the tile sets in her match albums. They are marked Tiffany\'s match, and you can tap Tiffany\'s picks to see only hers. Every other suggestion comes from color matching.'),
  ('Do I need an account?',
   'No. Sign in with your email only if you want your hearts and match cards saved on every device.'),
  ('My tile set or mat is not there. Can you add it?',
   'Partner brands\' full lines are being added all the time, and new launches go in as they come out. If yours is missing, send us the brand and the name through our ' + L("contact","contact form") + '.'),
 ]),
 ('Match albums and the Mat Gallery', [
  ('What is a match album?',
   f'A match album is a page for one tile set, filled with match cards. A match card is a digital mock-up of coordinating tiles, mat and racks, so you can see the whole table together, with a link to every piece. Browse the albums by tile set on the {L("mahjong-tile-matches","mahjong tile matches")} page.'),
  ('Can I request an album for my tile set?',
   f'Yes. Use the {L("request-an-album","album request")} form.'),
  ('What is the Mat Gallery?',
   f'The {L("mahjong-mats","Mat Gallery")} shows every mat in our library. Search it by name, or filter by color and brand. Choose a mat and you can see every match card it appears in, for each tile set it has been matched with.'),
  ('Do you have holiday mahjong matches?',
   f'Yes. {L("holiday-mahjong-matches","Holiday mahjong matches")} covers Christmas, Hanukkah and winter tile sets and mats.'),
 ]),
 ('About Mahj Matchmaker', [
  ('What is Mahj Matchmaker?',
   'Mahj Matchmaker is a styling guide for the American mahjong table. It began with two questions asked in mahjong Facebook groups hundreds of times a day: what mat goes with these tiles, and what tiles go with this mat? Tiffany started answering them with match cards, mock-ups that pair a tile set with coordinating mats and racks across 45+ brands. Today the site holds her match albums, a searchable Mat Gallery, and Find Your Mat-ch, a tool that lets you build the pairing yourself.'),
  ('Who is behind Mahj Matchmaker?',
   f'Tiffany, a certified Oh My Mahjong instructor with a design background. Every match album is put together by her. She also designed {L("find-your-match","Find Your Mat-ch")}, an interactive mahjong matching tool, to make her matching process and her mock-ups available to everyone. On her own mahj journey she saw the same two questions fill mahjong Facebook groups every day: what mat goes with these tiles, and what tiles go with this mat? Find Your Mat-ch answers both without sorting through hundreds of comments.'),
  ('Do you sell mahjong sets or mats?',
   'No. We do not currently sell or ship anything. Every piece links to the brand that makes it, and you buy from the brand.'),
  ('Is Mahj Matchmaker free? How do you make money?',
   'The site, the albums and Find Your Mat-ch are free. We are an affiliate partner of some of the brands we feature: when you buy through our links or use code MAHJMATCH, the brand pays us a small commission. It costs you nothing extra, and at all our partner brands the code saves you money, often a 10% discount or higher.'),
  ('How do I find out about new mahjong launches and restocks?',
   f'{L("brand-watch","Brand Watch")} lists what is launching, what is back in stock and which sales are on, across the brands we follow.'),
  ('Can I share a photo of my table, or get in touch?',
   f'Please do. Send photos through {L("share-your-table","Share Your Table")} and we may feature them, with credit. For anything else, use our {L("contact","contact form")}.'),
 ]),
]
Q = {q: a for _, qs in G for q, a in qs}
Q['What is Mahj Matchmaker?'] = (f'Mahj Matchmaker is a hub of mahjong matching resources for tiles, mats and racks across 45+ brands. It is part styling guide and part matching tool: {L("mahjong-tile-matches","match albums")} for the most-loved tile sets, {L("find-your-match","Find Your Mat-ch")} for building your own pairing, a searchable {L("mahjong-mats","Mat Gallery")}, a {L("blog","blog")}, and a community in our {FB}. It all began with two questions asked in mahjong Facebook groups hundreds of times a day: what mat goes with these tiles, and what tiles go with this mat?')
Q['Can I request an album for my tile set?'] = (f'Yes, and we love hearing which sets you want to see. Send yours through the {L("request-an-album","album request")} form. We build new albums for the most-requested tile sets first, so a request is a vote rather than a guarantee. If your set becomes an album, we will email you when it goes live. In the meantime, {L("find-your-match","Find Your Mat-ch")} can suggest matches for it right away.')
Q['I already own a mat. Can I start there?'] = 'Absolutely. Tap Start with a mat and swipe through the tile sets that match it, then add racks.'
Q['Do I need an account?'] = 'Nope. Sign in with your email only if you want your hearts and match cards saved on every device.'
Q['Will any mat work with any tile set?'] = Q['Will any mat work with any tile set?'].replace('That is what our matches are for.', 'Mixing brands is half the fun, and it is exactly what our matches are for.')
Q['Can I share a photo of my table, or get in touch?'] = Q['Can I share a photo of my table, or get in touch?'].replace('Please do.', 'Please do, we love seeing your tables!')
ORDER = [
 ('Start here', ['What is Mahj Matchmaker?', 'What is a match album?', 'What is Find Your Mat-ch?', 'What is the Mat Gallery?']),
 ('Discount code MAHJMATCH', [q for q, _ in G[0][1]]),
 ('Matching mats, racks and tiles', [q for q, _ in G[1][1]]),
 ('Using Find Your Mat-ch', ['I already own a mat. Can I start there?', "What are Tiffany's picks?", 'Do I need an account?', 'My tile set or mat is not there. Can you add it?']),
 ('Albums and more', ['Can I request an album for my tile set?', 'Do you have holiday mahjong matches?', 'How do I find out about new mahjong launches and restocks?']),
 ('About Mahj Matchmaker', ['Who is behind Mahj Matchmaker?', 'Do you sell mahjong sets or mats?', 'Is Mahj Matchmaker free? How do you make money?', 'Can I share a photo of my table, or get in touch?']),
]
used = [q for _, qs in ORDER for q in qs]
assert sorted(used) == sorted(Q), set(Q) ^ set(used)
G = [(g, [(q, Q[q]) for q in qs]) for g, qs in ORDER]
slug = lambda q: re.sub(r'[^a-z0-9]+', '-', q.lower().replace("'", '')).strip('-')
assert len({slug(q) for q in Q}) == len(Q)
strip = lambda s: re.sub(r'<[^>]+>', '', s)
schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for _, qs in G for q, a in qs]}
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(here + '/preview', exist_ok=True)
json.dump(schema, open(here + '/faq-schema.json', 'w'), indent=1, ensure_ascii=False)
page = f'<h1>{H1}</h1>\n<p class="mmfaq-intro">{INTRO}</p>\n' + ''.join(
    f'<h2>{g}</h2>\n' + ''.join(f'<h3 id="{slug(q)}">{html.escape(q)}</h3>\n<p>{a}</p>\n' for q, a in qs) for g, qs in G)
STYLE = ('<style>.fe-block:has(.mm-privacy){grid-column:2 / -2 !important}</style>'
         '<style>.mm-privacy{background:#fffaf5;color:#283445;border-radius:18px;padding:28px 24px;box-sizing:border-box;line-height:1.6;font-size:16px}'
         '.mm-privacy p,.mm-privacy li{color:#283445}.mm-privacy a{color:#c8325f}.mm-privacy h1{color:#05468a;margin:0 0 .3em;font-size:2em;line-height:1.15}'
         '.mmfaq h2{color:#05468a;font-size:1.45em;line-height:1.2;margin:1.5em 0 .2em;padding-top:.9em;border-top:2px solid #f1dfe6}'
         '.mmfaq h3{font-family:inherit;font-style:normal;font-weight:700;font-size:1.05em;line-height:1.4;letter-spacing:0;text-transform:none;color:#283445;margin:1.1em 0 .2em;scroll-margin-top:110px}'
         '.mmfaq p{margin:0 0 .6em}.mmfaq-intro{font-size:1.05em}</style>')  # live card look kept from the old /faq block (Dec 7 save)
block = f'{STYLE}<div class="mm-privacy mm-faq mmfaq" style="max-width:760px;margin:0 auto;">\n{page}</div>\n<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n'
open(here + '/faq-block.html', 'w').write(block)
n = sum(len(qs) for _, qs in G); links = sorted(set(re.findall(r'href="([^"]+)"', page)))
assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))
assert 'Dapper' not in block and not re.search(r'20\d\d|January|February|March|April|May |June|July|August|September|October|November|December', strip(page))
changes = [
 ('Title', f'{TITLE} ({len(TITLE)} characters). The draft title ran to 76 and would be cut off in results. This one leads with what people search: mat, rack, discount code.'),
 ('Search description', f'{DESC} ({len(DESC)} characters, fits without being cut). Names the code, the 10%, and Oh My Mahjong.'),
 ('Page heading', f'"{H1}" replaces "Questions, answered", which tells Google nothing. A two-sentence opener under it states what the site is and the code in plain words.'),
 ('Order', 'Starts with the four basics (what Mahj Matchmaker is, what a match album is, what Find Your Mat-ch is, what the Mat Gallery is), with the code in the opening lines. Then the discount code, then how to match, then using the tool, albums, and About.'),
 ('Your 3:36am edits', 'Opening and "What is Mahj Matchmaker?" now describe a hub of matching resources (albums, Find Your Mat-ch, Mat Gallery, blog, Facebook group) with "styling guide" kept as part of it. Album requests are worded as a vote, not a promise. A few answers warmed up.'),
 ('New questions people search', 'Does MAHJMATCH work at Oh My Mahjong? · How do I match a mahjong mat to my tile set? · What size is a mahjong mat? · Will any mat work with any tile set? · Do I need racks and pushers? · How many tiles are in an American mahjong set? · Can I match a mat I already own, or one that is retired?'),
 ('Facts checked', 'Mat size: Oh My Mahjong lists its full-size mats at 33 x 33 inches (its own product pages and three retailers); other brands list 31.5 to 33.5 inches; mini mats 20 to 22. Racks: brands list 18, 18.5, 19 and 20 inches. Tiles: 152 in American mahjong (108 suits, 28 winds and dragons, 8 flowers, 8 jokers). Partner brands: 47 code pages are live today, so "45+" is safe.'),
 ('Your Dec 7 edits', 'Certified Oh My Mahjong instructor restored. "What is Mahj Matchmaker" and "Who is behind it" rewritten with the Facebook-group origin story. Find Your Mat-ch answers now cover color sampling, Tiffany\'s picks, color filters, shopping by direct link, emailing links, saved favorites and the code. Mat sizes are the two common ones (33 and 31.5 inches). Travel sets noted as the exception. Match cards described as digital mock-ups. Mat Gallery described as searchable and filterable, with every match card for a chosen mat. "How are matches chosen?" became "What are Tiffany\'s picks?" so it no longer repeats the matching answer.'),
 ('Internal links', f'{len(links)} pages linked, all checked live: adds the Oh My Mahjong code page and the tile matches page, which the draft never linked.'),
 ('Merged or cut', '"Is it free?" and "How do you make money?" are one question. "Share a photo" and "How do I reach you?" are one. "Requesters are the first to hear" is cut until album emails go out. "Why do I see sold-out mats?" became the retired-mat question. The Dapper question stays out.'),
 ('Later edits', 'We do not "currently" sell anything. Affiliate partner of "some of" the brands. The code saves money at all partner brands, often 10% or higher. Contact goes to the contact form; the email address is off the page.'),
 ('Wording', 'American spelling (color). No dates anywhere on the page. "Discount code" throughout, never coupon or promo.'),
 ('Schema', f'FAQPage data for all {n} questions, built from the same text as the page so the two can never disagree. Honest note: Google rarely shows FAQ drop-downs for sites like ours now; the data is there so Google and its AI Overview can read each question and answer cleanly.'),
]
asks = [
 'Read the answers you rewrote on Dec 7 (What is Mahj Matchmaker, Who is behind it, How do I match, What is Find Your Mat-ch, Tiffany\'s picks, match album, Mat Gallery) and change any wording that still sounds off.',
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
