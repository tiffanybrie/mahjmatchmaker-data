# Every partner vs the LIVE Find Your Mat-ch (Dec 12 2026, live build 1.25.21)

Asked by Tiffany on Dec 11, after she found Mah Jongg Maven missing herself: "Audit EVERY partner brand against the LIVE app, not against config lists."

## Method
- **Partners:** the 47 brands on the live /mahjong-discount-codes page (schema list), plus approved brands in partners-pipeline.json. Removed brands (Mahjong Row, Mahjong Co.) are left out.
- **Live:** read from the live FYM build itself (live.json, then the pinned index through git). Counts are visible tile sets, mats and racks. "In the build" means any product key, shown or hidden.
- **Store:** the partner watch snapshot from Dec 11, 7:19pm. Shopify stores are read through products.json; Maven through the WooCommerce API; Amanda Toppe, Soirée and Wren through Squarespace JSON. A store item counts if it is in stock: tile sets at $150 or more, mats and racks. Accessories, minis, bundles and travel items are filtered out with the same filter partner_coverage uses.
- **Missing:** in the store and not in the live build at all.
- **Her rules applied:** curated-brands (Splash: no tile sets; Maven: one per colour and clean photos only; big-catalog pace) and the excuse file (her recorded decisions).
- **Not checked here:** whether each "missing" item is a real full-size product. Brewtifully is the clearest case: 128 "tile sets" may include custom and personalized listings. Each owner confirms on the listing before adding.

## Results
- **In the brand grid:** every partner with products to match has something live. Three have nothing, each by her own recorded decision, now in config/partner-coverage-excuse.json: Mini Mahjer (no mini sets, Oct 26), Mahjong Studios (removed Oct 26, to revisit together) and The Mahjong Press (sells cards). I Love Mahj was already excused (nothing to match).
- **Platform:** 43 stores are Shopify and read by the partner watch. Mah Jongg Maven is WooCommerce and Amanda Toppe, Soirée and Wren are Squarespace, all read by nonshopify_watch. Every partner store with products is read by a job.
- **Biggest under-coverage**, by items missing from the live build:
  - Brewtifully: 128 tile sets, 231 mats, 6 racks (only 1 set and 17 mats live; partner since Nov 18)
  - Maven: 79 tile sets (most of them dropped by her one-per-colour rule), 31 mats, 30 racks
  - Britt Mills: 46 mats (counted after twins)
  - Spools: 15 mats
  - Bespoke: 16 tile sets
  - Noli June: 8 sets, 2 mats, 3 racks
  - My Fair: 7 sets, 5 mats, 3 racks
  - Bam!: 6 sets
  - Mahjong Register: 12 mats, 10 racks
  - Sweet Jojo: 5 mats, 12 racks
  - Amanda Toppe: 9 mats
  - Bam Bird: 9 mats
  - Mahj Mood: 8 racks
  - Peace Love: 8 mats
  - Big-catalog brands at her slow pace (Mahjong by SI, Splash mats, Let's Be Besties) are the ceiling, not the target.
- **The 11 null brands in fym_extra_brands.json:** none is a partner, since none is on the codes page or the pipeline. Royal Mahjong Society is a partner under "The Royal Mahjong Society" and is covered: 12 sets, 8 mats, 2 racks. "The Mahjong Club" is a name clash with Charleston Mahjong Club. Ozark has 7 mats live as an allowed non-partner. Woodlands, Brooklyn, Kat Hollo, Nawuno, Mahjong Supply Co, Oh Hello Mahj, Bam & Dot and Mahj Life have nothing live and are not partners.

## Full table
| Brand | Live tiles / mats / racks | Store tiles / mats / racks | Missing | Platform | Store read by | Flags | Rules |
| Amanda Toppe | 0 / 10 / 0 | 0 / 10 / 0 | 0 / 9 / 0 | Squarespace | nonshopify_watch (squarespace) | 9 mats not in FYM |  |
| Anders Ruff | 8 / 61 / 7 | 9 / 59 / 13 | 2 / 2 / 6 | Shopify | partner watch (Shopify) | 2 tiles not in FYM; 2 mats not in FYM; 6 racks not in FYM |  |
| Averill Mahjong | 5 / 1 / 0 | 3 / 1 / 0 | 1 / 0 / 0 | Shopify | partner watch (Shopify) | 1 tiles not in FYM |  |
| Bam Bird Boutique | 16 / 34 / 19 | 7 / 18 / 5 | 1 / 9 / 1 | Shopify | partner watch (Shopify) | 1 tiles not in FYM; 9 mats not in FYM; 1 racks not in FYM |  |
| Bam! Let's Mahjong | 18 / 14 / 8 | 8 / 15 / 9 | 6 / 1 / 0 | Shopify | partner watch (Shopify) | 6 tiles not in FYM; 1 mats not in FYM |  |
| Bespoke Mahjong | 31 / 74 / 7 | 31 / 45 / 6 | 16 / 1 / 0 | Shopify | partner watch (Shopify) | 16 tiles not in FYM; 1 mats not in FYM |  |
| Bird & Bamboo | 6 / 16 / 93 | 4 / 15 / 2 | 0 / 0 / 2 | Shopify | partner watch (Shopify) | 2 racks not in FYM |  |
| Bird Bam Tiles | 3 / 5 / 1 | 1 / 1 / 1 | 0 / 0 / 1 | Shopify | partner watch (Shopify) | 1 racks not in FYM |  |
| Brewtifully | 1 / 17 / 0 | 129 / 248 / 6 | 128 / 231 / 6 | Shopify | partner watch (Shopify) | 128 tiles not in FYM; 231 mats not in FYM; 6 racks not in FYM |  |
| Britt Mills | 0 / 50 / 0 | 0 / 89 / 0 | 0 / 46 / 0 | Shopify | partner watch (Shopify) | 46 mats not in FYM |  |
| Charleston Mahjong Club | 6 / 18 / 4 | 4 / 4 / 2 | 0 / 1 / 0 | Shopify | partner watch (Shopify) | 1 mats not in FYM |  |
| Fait à Main | 0 / 9 / 0 | 0 / 1 / 1 | 0 / 1 / 1 | Shopify | partner watch (Shopify) | 1 mats not in FYM; 1 racks not in FYM |  |
| Hip Hip Mahjong | 10 / 15 / 4 | 9 / 15 / 4 | 1 / 0 / 1 | Shopify | partner watch (Shopify) | 1 tiles not in FYM; 1 racks not in FYM |  |
| I Love Mahj | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | unknown | NONE: no job reads this store | not in the app, excused: no mats/tiles/racks to match (Tiffany Oct 26 11:28pm) |  |
| Lemondrop Mahjong Co. | 1 / 11 / 0 | 1 / 10 / 0 | 0 / 1 / 0 | Shopify | partner watch (Shopify) | 1 mats not in FYM |  |
| Let's Be Besties | 0 / 547 / 0 | 0 / 598 / 2 | 0 / 84 / 2 | Shopify | partner watch (Shopify) | 84 mats not in FYM (curated: her rules + pace); 2 racks not in FYM (curated: her rules + pace) |  |
| Let's Mahj On | 14 / 24 / 2 | 13 / 12 / 3 | 0 / 5 / 0 | Shopify | partner watch (Shopify) | 5 mats not in FYM |  |
| Mah Jongg Maven | 25 / 0 / 0 | 99 / 31 / 30 | 79 / 31 / 30 | WooCommerce | nonshopify_watch (woo) | 79 tiles not in FYM (curated: her rules + pace); 31 mats not in FYM (curated: her rules + pace); 30 racks not in FYM (curated: her rules + pace) | Tiffany Nov 11 5:27pm: bring them in. Drop a 2-layer where a... |
| Mahj Mood | 9 / 17 / 14 | 6 / 10 / 17 | 0 / 0 / 8 | Shopify | partner watch (Shopify) | 8 racks not in FYM |  |
| Mahj Pit | 6 / 24 / 1 | 3 / 5 / 3 | 0 / 0 / 3 | Shopify | partner watch (Shopify) | 3 racks not in FYM |  |
| Mahj Squad | 5 / 21 / 0 | 3 / 22 / 3 | 1 / 1 / 2 | Shopify | partner watch (Shopify) | 1 tiles not in FYM; 1 mats not in FYM; 2 racks not in FYM |  |
| Mahjong Register | 0 / 34 / 17 | 0 / 35 / 11 | 0 / 12 / 10 | Shopify | partner watch (Shopify) | 12 mats not in FYM; 10 racks not in FYM |  |
| Mahjong Studios | 0 / 0 / 0 | 26 / 0 / 53 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | 13 racks excused: Tiffany Oct 26 9:23am (ANSWERS l.259): Mahjong Studios removed from FY; not in the app, excused: Tiffany Oct 26 9:23am (ANSWERS l.259): Mahjong Studios removed from FYM complete |  |
| Mahjong by SI | 0 / 24 / 0 | 0 / 1392 / 0 | 0 / 1374 / 0 | Shopify | partner watch (Shopify) | 1374 mats not in FYM (curated: her rules + pace) |  |
| Maison Mahj | 6 / 20 / 0 | 1 / 16 / 4 | 0 / 0 / 4 | Shopify | partner watch (Shopify) | 4 racks not in FYM |  |
| Middle & Main Mahjong | 7 / 10 / 7 | 6 / 9 / 8 | 0 / 0 / 4 | Shopify | partner watch (Shopify) | 4 racks not in FYM |  |
| Mini Mahjer | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | not in the app, excused: Tiffany Oct 26 9:13am (ANSWERS l.253): NO, no mini/travel sets in FYM; Mini Mahj |  |
| Miss Mahjong | 7 / 30 / 16 | 8 / 31 / 12 | 2 / 0 / 0 | Shopify | partner watch (Shopify) | 2 tiles not in FYM |  |
| My Fair Mahjong | 20 / 21 / 24 | 20 / 16 / 4 | 7 / 5 / 3 | Shopify | partner watch (Shopify) | 7 tiles not in FYM; 5 mats not in FYM; 3 racks not in FYM |  |
| Noli June | 4 / 13 / 0 | 12 / 15 / 3 | 8 / 2 / 3 | Shopify | partner watch (Shopify) | 8 tiles not in FYM; 2 mats not in FYM; 3 racks not in FYM |  |
| Oh My Mahjong | 38 / 69 / 12 | 27 / 34 / 9 | 1 / 5 / 0 | Shopify | partner watch (Shopify) | 1 tiles not in FYM; 5 mats not in FYM |  |
| Peace Love Mahjong | 9 / 57 / 28 | 0 / 8 / 2 | 0 / 8 / 1 | Shopify | partner watch (Shopify) | 8 mats not in FYM; 1 racks not in FYM |  |
| Splash of Color | 0 / 7 / 0 | 71 / 682 / 54 | 0 / 640 / 54 | Shopify | partner watch (Shopify) | 71 tiles excused: Tiffany Nov 11 5:13pm EXECUTIVE DECISION: no Splash of Color tile sets; 640 mats not in FYM (curated: her rules + pace); 54 racks not in FYM (curated: her rules + pace) |  |
| Spools | 0 / 5 / 0 | 1 / 19 / 0 | 1 / 15 / 0 | Shopify | partner watch (Shopify) | 1 tiles not in FYM; 15 mats not in FYM |  |
| Sweet Jojo Mahjong | 30 / 51 / 7 | 27 / 55 / 12 | 0 / 5 / 12 | Shopify | partner watch (Shopify) | 5 mats not in FYM; 12 racks not in FYM |  |
| The Mahjong Press | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | unknown | NONE: no job reads this store | not in the app, excused: Tiffany Nov 11 1:39pm (ANSWERS l.1390): The Mahjong Press sells mahjong CARDS, n |  |
| Tigre de Tartan | 3 / 30 / 5 | 4 / 23 / 0 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | 8 mats excused: Dec 5 coverage run: the 4 Scalamandre mats are preorder/coming-soon, f |  |
| Virora Mahjong | 17 / 12 / 7 | 7 / 10 / 6 | 1 / 0 / 5 | Shopify | partner watch (Shopify) | 1 tiles not in FYM; 5 racks not in FYM |  |
| Wren Mats | 0 / 25 / 0 | 0 / 17 / 0 | 0 / 1 / 0 | Squarespace | nonshopify_watch (squarespace) | 1 mats not in FYM |  |
| YOLO Mahjong | 1 / 69 / 2 | 1 / 58 / 2 | 0 / 4 / 0 | Shopify | partner watch (Shopify) | 4 mats not in FYM |  |
| Yellow Mountain Imports | 40 / 0 / 12 | 2 / 0 / 8 | 0 / 0 / 3 | Shopify | partner watch (Shopify) | 3 racks not in FYM |  |
| Amahj | 11 / 8 / 0 | 8 / 7 / 0 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | ok |  |
| Mac + Miller Mahjong | 6 / 7 / 0 | 5 / 10 / 0 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | ok |  |
| Mahj & Vine | 0 / 16 / 0 | 0 / 13 / 0 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | ok |  |
| Mahjilune | 0 / 11 / 0 | 0 / 11 / 0 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | ok |  |
| Soirée All Day | 0 / 12 / 0 | 0 / 12 / 0 | 0 / 0 / 0 | Squarespace | nonshopify_watch (squarespace) | ok |  |
| The Royal Mahjong Society | 12 / 8 / 2 | 6 / 8 / 2 | 0 / 0 / 0 | Shopify | partner watch (Shopify) | ok |  |

## The standing check (what makes this not a gap file)
- **Script:** scripts/rebuild/partner_fym_live.py on the rebuild branch. It runs on the front door, so every sweep (3 a day) re-reads the live app, the live codes page and the snapshot.
- **Gap ledger:** every gap gets a row in docs/rebuild/partner-fym-gaps.json (rebuild branch) with first_seen, owner and due.
- **ALARM** (exit 1, front door line; the sweep turns it into ONE hq/now item + ONE push) when:
  - a partner has nothing live, with no recorded decision
  - a gap has had no owner for more than 48h
  - an owned gap is past due
  - the live build, codes page or snapshot cannot be read (tested on all three paths)
- **Why the old check missed Maven:** partner_coverage compared the store with config/fym-items-index.json (a config list, not the live app), and its gap line had no owner or clock.
