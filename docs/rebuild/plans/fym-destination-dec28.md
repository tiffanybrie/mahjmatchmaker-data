# FYM as a destination for every brand (Tiffany Dec 28, 6:45pm ET, to rebuild)

Her words: bring in products from brands that are not partners; FYM should be "a destination for all the things", with
preferential treatment for partners (albums + Tiffany's matches stay partner-only, except Sunday Mahjong as her personal hat tip).
Goes into the 2027 plan.

## Brand list (research Dec 28; sources: docs/analytics/SEARCH-DEMAND-2026-12-18.md (only "code" queries, Nov 20-Dec 17),
## docs/partners/PROSPECTS-2026-12.md, config/tnt-recs.json, config/fb-groups.json, Brand Watch IG reads)
| # | Brand | Host | In FYM now | Evidence | Program |
|---|---|---|---|---|---|
| 1 | Sunday Mahjong | sundaymahjong.com (readable) | allowed non-partner, whole line | 97 code impressions; 6 FB-group recs | none; her hat tip, gets albums |
| 2 | Mahj Tile Haus | mahjtilehaus.com (readable) | 3 matched mats, no tile sets | code searches; 675 reviews; sells out | affiliate page, never answered; ShopMy 0% |
| 3 | Mahj & Co | mahjandco.com (BLOCKED) | not in | biggest non-partner code demand (95+22+85) | PUBLIC Awin 5% (merchant 131363): signup needs her password |
| 4 | The Mahjong Line | themahjongline.com (readable) | not in (she removed Oct 20) | #2 generic code search | teachers-only ambassador; her call |
| 5 | The Mahjong House | themahjonghouse.com (readable) | not in | coupon pages, Anthropologie | declined Nov 11: do not contact; can list without code |
| 6 | Ozark Mahjongg | www.ozarkmahjongg.com (Wix) | allowed, 7 mats | top code autocomplete | none |
| 7 | Luxe Mahjong | luxemahjong.com (readable) | 1 mat | coupon pages | UpPromote paused until Jan; follow up ~Jan 5 |
| 8 | WRONG BRAND (Tiffany Dec 28 10:45pm: "It's Woodland Mahjong, not Woodland Mahjong Society... they're not known for Nutcracker mats"). Woodlands Mahjong Society | woodlandsmahjongsociety.com (BLOCKED) | not in | private FB group 1.9K; Nutcracker mats recommended | social club (The Woodlands, TX); mats, no tile sets on record |
| 9 | Haute Mahjong | hautemahjong.com (BLOCKED?) | not in | #1 code autocomplete; Thingtesting | none found |
| 10 | Mahj Days / My Mahjong Trove / That Mahjong Moment | mahjdays.com, mymahjongtrove.com, thatmahjongmoment.com | not in | code autocomplete | public programs (UpPromote / GoAffPro / Simple Affiliate) |
| 11 | Lucky Daughters / Lucky Bam / Bougie | luckydaughters.com, luckybam.com, bougiemahjong.com | Bougie allowed | autocomplete; Lucky Bam 20 code impressions | Lucky Daughters said no Oct 7 |
| 12 | Fun Fun Mahjong ("Fun Mahjong") | funfunmahjong.com (BLOCKED) | not in | she hears it often | she applied Dec 19 (UpPromote 10%): may become a partner |
| - | Bloomjong | bloomjong.com (BLOCKED) | partner, nothing in yet | | 3 tile sets, 6 mats, 7 racks waiting |

Data gaps: no Search Console export of plain brand queries (only "code" queries); Facebook/Instagram not readable from here.

## FYM limits (measured on live 1.25.48)
- index.html 1,487,229 B vs 1,500,000 budget: ~13 KB left. A tile set costs ~0.5-0.6 KB in the page (tile 244 B + set 241 B +
  photo index entries ~50 B each); every photo of any product adds a ~50 B entry to CFG.idx (287 KB, 5,695 entries); every release
  adds a chunk entry (622 chunks). So ~20 tile sets or ~250 mats before the page is over budget. FIX (rebuild, next): move CFG.idx
  and chunk list out of the page into a file the app loads with the first photo chunk; frees ~280 KB.
- c/d/m-all.json 2.04 MB vs 5 MB per-file budget (~740 B per mat): room for ~4,000 more mats; then split by letter/brand.
- First screen 1.12 MB gz vs 2 MB: fine.
- c/rk.json rankings 6.8 MB (tools only, sets x mats): grows with sets x mats; build time grows with it.
- Daily run: prep 10-40 min (store reads), photo checks (cached after first decision), gate ~10 min, QA 15-60 min. Fine at 2x brands.
- Partner preference already in code: partner flag pa; big-catalog cap BCX; non-partner brands are allow-listed in
  builder/fym_flags/nonpartner_allow.json (locks.json says edit only with her approval: she approved the direction Dec 28).

## CORRECTION (Dec 28 10:45pm ET, Tiffany)
The brand she wants is **Woodland Mahjong**, NOT Woodlands Mahjong Society (a Woodlands TX club; @woodlandsmahjongsociety; Nutcracker mats). The Nov 17 outreach also went to the Society (to a made-up address, woodlandsmahjongsociety@gmail.com, which bounced). Every "Woodlands" row in our notes that names the Society, Nutcracker mats or woodlandsmahjongsociety.com is the wrong brand. Woodland Mahjong's handle and site come from her; not guessed again.
