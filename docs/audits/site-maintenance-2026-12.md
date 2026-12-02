# Site maintenance, December 2026 (run Tue Dec 1, 8:37pm ET)

Browser bridge was offline (device not connected), so everything below was done by curl. Skipped: step 3 (mobile layout, needs the browser pane). Squarespace edits are DESK OPS lines, none made.

## Counts
- Sitemap: 142 pages, all 200 (0 internal 404s).
- Outbound links checked: 1,599 unique (894 Shopify product links via `.js`). 1,451 OK, 98 returned 404, 50 not checkable (403: 7 Etsy, 43 ShopMy go.shopmy.us links).
- **Dead links still on LIVE album cards (should become Retired): 32 distinct dead URLs across about 60 cards.** Oh My Mahjong ones were confirmed against products.json (255 products): Sugarplum (23 cards), Vivara (18), Astor (17), Darjeeling (13), Vanderbilt (8), Dapper (7), Esme (7), Year of the Horse (2), Cognac (1), Liberty (1). Back in stock (Retired card whose mat is back): not determinable by curl from names, 0 found among OMM.
- Dead links on non-card pages: OMM starter kits + Pearlescent tile set (album pages, buying guide, Heron blog post), ~45 Mahjong Register preorder copies and 13 Let's Be Besties collab mats on their code pages, Sunday tile sets, Mahjong by Si x6, Averill Monet's Garden, Rebecca Illustrated Apres, Miss Classic tile set, YOLO round mat, Charleston Ski Club toile.
- Discount pages: 47 brand pages, newest-dated Nov 16-Dec 1, none older than 1 month. 5 pages show no parseable date (wren-mats, sunday-mahjong, spools, lemondrop-mahjong, bird-bam-tiles). `brand_page_text.py`: 47 checked, 0 FAIL.
- Layout issues: not checked (browser offline).

## Live cards with a dead product link
| Dead URL | Cards | Albums (first 6) | Example card |
|---|---|---|---|
| `mahjongregister.com/products/preorder-moonlit-crane-premium-mahjong-mat-33-estim` | 20 | amara, coquette, dandy, emerald, gatsby, glitterville | Jade + Very Merry Wreath |
| `www.ohmymahjong.com/products/sugarplum-mat` | 23 | amara, birdie, coquette, dandy, emerald, glitterville | Jade + Sugarplum |
| `www.ohmymahjong.com/products/darjeeling-mat-w-tube` | 13 | dandy, drake, gatsby, glow-wild, heritage, heritage-2-0 | Malachite + Darjeeling |
| `www.ohmymahjong.com/products/dapper-mat-w-tube` | 7 | drake, gatsby, heritage, heritage-2-0, malachite, smith | Malachite + Dapper 2 |
| `mahjongregister.com/products/preorder-letters-to-santa-premium-mahjong-mat-33-es` | 7 | heritage-2-0, holiday, malachite, nantucket | Malachite + Letters to Santa |
| `www.ohmymahjong.com/products/vivara-mat-w-tube` | 17 | amara, coquette, dandy, emerald, gatsby, gemma | Lagoon + Vivara |
| `www.ohmymahjong.com/products/esme-mat-w-tube` | 7 | emerald, glow-wild, lagoon, seabreeze, shangri-la, talulah | Lagoon + Esme |
| `www.ohmymahjong.com/products/astor-mat-w-tube` | 16 | dandy, gatsby, gemma, heritage, heritage-2-0, lagoon | Lagoon + Astor |
| `tigredetartan.com/discount/MAHJMATCH?redirect=%2Fproducts%2Fmahjong-mat-no-cut-o` | 7 | brownstone-bloom, heritage, heritage-2-0, nantucket, palm-royale, sierra | Tortoise + Nantucket Basket |
| `www.ohmymahjong.com/products/vanderbilt-mat-w-tube` | 8 | drake, gatsby, gemma, heritage, heritage-2-0, osler | Drake + Vanderbilt |
| `www.ohmymahjong.com/products/year-of-the-horse-mat` | 2 | glow-wild, osler | Glow Wild + Year of the Horse |
| `go.shopmy.us/p-95959041` | 5 | birdie, gemma, lola, moonlight, osler | Moonlight + Ski Club Periwinkle |
| `mahjongregister.com/products/pre-order-snowflake-lodge-premium-mahjong-mat-33-es` | 4 | holiday, moonlight, osler, smith | Moonlight + Snowflake Lodge |
| `sundaymahjong.com/products/rattan-premium-mahjong-mat-blue` | 1 | sierra | Sierra + Blue Rattan |
| `hutchandnook.com/products/mahjong-mat-moody-mat-songbird-bloom` | 2 | solara, willow | Solara + Songbird Bloom |
| `mahjongrowandco.com/products/autumn-saffron-mat` | 4 | brownstone-bloom, gatsby, heritage-2-0, sunday-tile-set | Heritage 2.0 + Autumn Saffron |
| `tigredetartan.com/products/mahjong-mat-no-cut-out-nantucket-basket-tdt-for-cente` | 2 | gatsby, willow | Willow + Nantucket Basket |
| `splashofcolorco.com/products/peony-parasol-mahjong-mat-sleek-surface` | 1 | pippa | Pippa + Peony & Parasol |
| `www.loveshackfancy.com/products/pink-floral-designer-mahjong-mat` | 1 | coquette | Coquette + Fleur |
| `www.charlestonmahjongclub.com/products/the-ski-club-mat-in-toile-w-matching-bag` | 2 | holiday | Nivalee + Ski Club Periwinkle |
| `www.ohmymahjong.com/products/cognac-mat` | 1 | holiday | December 1994 + Cognac |
| `www.ohmymahjong.com/products/liberty-mat-w-tube` | 1 | holiday | December 1994 + Liberty |
| `mahjongco.com/products/mahjong-mat-vintage-oxblood-leather-sclp` | 1 | sunday-tile-set | Sunday Tile Set + Vintage Oxblood Leather |
| `mahjongco.com/products/mahjong-by-si-highland-house-mahjong-mat` | 1 | sunday-tile-set | Sunday Tile Set + Highland Heritage Plaid |
| `mahjongco.com/products/mahjong-by-si-tracing-the-tides-mahjong-mat` | 1 | sunday-tile-set | Sunday Tile Set + Tracing the Tides |
| `mahjongco.com/products/gatsby-mahjong-mat` | 1 | sunday-tile-set | Sunday Tile Set + Gatsby |
| `mahjongco.com/products/mahjong-by-si-the-hunt-club-mahjong-mat` | 1 | sunday-tile-set | Sunday Tile Set + The Hunt Club |
| `mahjongco.com/products/the-lodge-mahjong-mat` | 1 | sunday-tile-set | Sunday Tile Set + The Lodge |
| `mahjongregister.com/products/preorder-buttercup-cherie-premium-mahjong-mat-33-es` | 1 | brownstone-bloom | Brownstone Bloom + Pretty in Plum Premium |
| `mahjongregister.com/products/pre-order-coral-aqua-double-sided-leatherette-mahjo` | 1 | juniper | Juniper + Emerald Teal & Celadon Leatherette |
| `mahjongregister.com/products/pre-order-coral-aqua-double-sided-leatherette-mahjo` | 1 | juniper | Juniper + Emerald Teal & Celadon Leatherette |
| `silkmahjong.com/products/mahjong-mat-2994012` | 1 | deco-lagoon | Deco (Lagoon) + Crane Cloud |
