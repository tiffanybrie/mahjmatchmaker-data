# Brand Watch: "Latest from our top brands" feed (LIVE from Thu Dec 31 2026)
Tiffany Dec 31 1:55am (her idea) + 2:00am ("I don't really have time for the mock-up stuff. You've just kind of got to do it. And if I hate it, I'll tell you to take it down").
- WHERE: bottom of /brand-watch, under all the news sections. Built by scripts/site_brand_watch.py on EVERY Brand Watch build (three times a day by the Partner watch), from config/partner-products-snapshot.json. No hand edits.
- WHAT: 6 newest listings (store's own publish date) at each of 5 stores, in this order: Oh My Mahjong, Bam Bird Boutique, Miss Mahjong, My Fair Mahjong, Anders Ruff. Tiles, mats and racks only, in stock or on pre-order, with a photo that loads.
- HONEST LABELS: "Listed <date>" = the store's publish date. Never "NEW" (a relisted old product is not new). LoveShackFancy items are left out (our code does not apply). Keepsakes, frames, printables, caddies, gift cards are left out.
- Each brand heading links to our code page for that brand ("<Brand> discount code: MAHJMATCH"). Every Shop button carries the code the same way as the rest of the page.
- First line of the page (her wording, Dec 31): "Code MAHJMATCH saves 10% or more at checkout at brands like Oh My Mahjong, Bam Bird Boutique, My Fair Mahjong and many more. The saving is shown on each item." + link to /mahjong-discount-codes.
- Brand filter: the feed brands are always in the list, so Oh My Mahjong never drops off it. Picking a brand also filters the feed; a tab other than All hides the feed.
- Main's two changes to her idea, told to her 1:57am: not tuned to rank for "oh my mahjong discount code" (the code page keeps that job); Oh My Mahjong listed once.
- GOOGLE: the live page swaps this block in by script; what Google reads without script is the PASTED copy (page-block-loader.html). Paste it after the first publish. ONE indexing request, by the indexing task, her yes Dec 31 2:01am.
- TAKE IT DOWN: set _FEED_BRANDS = [] in scripts/site_brand_watch.py and build.

## Partner brand codes, short list (LIVE Thu Dec 31 2026; Tiffany 2:07am)
Her words: the code image "the same way that we show it on the discount code page ... to live below the product feeds", then "relisting the codes by name with each brand and what the exact discount code is under that image ... an abbreviated version"; the page becomes "a hybrid": latest products from all partner brands + discount codes. Not replacing /mahjong-discount-codes in the nav.
- Under the feed: h2 "Mahjong discount codes for every partner brand", the hub's partner graphic, then one line per brand: brand name (links to OUR code page for that brand) + the hub's own vetted line, word for word ("10% off with MAHJMATCH (excludes racks)").
- Data: config/brand-watch-codes.json, written by scripts/watch/brand_watch_codes.py from the LIVE hub's ItemList. RUN IT when a partner is added or removed or terms change (onboarding step). Never: Yellow Mountain, a brand with no code yet, a typed code beside Tigre de Tartan.
- Image: _CODES_IMG in scripts/site_brand_watch.py = the hub's graphic (Partner Brands Dec 9 2026). When the hub graphic is replaced, change it there.

## The code graphic and list are tied to the codes hub (Tiffany Dec 31 2026 2:28am)
- Every Brand Watch build first runs scripts/watch/brand_watch_codes.py, which reads the LIVE /mahjong-discount-codes page: its partner graphic address and its brand list. Change the graphic or a brand on the hub and the next build (three a day) carries it to Brand Watch for visitors. Nothing to remember.
- Google's plain copy of Brand Watch is the pasted loader, which only a chat can paste. scripts/checks/brand_watch_codes_tied.py (front door) FAILS when the hub's graphic or brand list differs from that pasted copy; a fail = Main pastes page-block-loader.html the same day.
- KNOWN, OPEN: the graphic is 1080x1350 (scripts/hubgraphic/partners.py is written in fixed pixels and crops some logos out of the old picture), so its small text is soft on big and high-density screens on BOTH pages (her note 2:28am). Fix = rebuild at 2160x2700 from logo files, on the brand suite, one sample to her first.
