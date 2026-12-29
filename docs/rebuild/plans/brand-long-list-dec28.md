# Mahj Matchmaker: long list of non-partner brands (research, Dec 29 2026)

Research only. Nothing was edited in the repo, nothing was sent, and nothing was signed up for. All 48 current partners in `builder/fym_flags/nonpartner_allow.json` "partners" are left out (Oh My Mahjong, Miss Mahjong, Mahjong Studios, Mahj Mood, Maison Mahj, YMI and the rest). Mahjong Row & Co. is on that list, but the owner says it is no longer a partner, so it is listed below as a former partner whose mats only can be matched.

**Total: 112 brands. A = 30, B = 51, C = 31.**

## Sources and key
- **Store counts** come from each store's public `/products.json`, read Dec 29 2026 from this session (max 750). The tiles/mats/racks split is a keyword count from product titles, so treat it as rough ("~"). "Other" (bags, cards, bundles, accessories) is not shown. Only hosts on this session's network allowlist could be read. Every other store is "unknown (not readable here)", or uses the Dec 10 count from `docs/partners/PROSPECTS-2026-12.md`, marked "(Dec 10)".
- **AC** = Google autocomplete, Dec 10, from PROSPECTS-2026-12.md. "AC: code" means "<brand> discount code" is a top-10 completion. **AC++** means the brand also shows up in the generic "mahjong discount code" completions. **AC #1** means "discount code" is the brand's first completion.
- **TNT n** = mentions in Tiles & Tablescapes Facebook-group recs (`config/tnt-recs.json`: recs plus nonpartner_out).
- **IG watch** = the brand is in `config/watch-major-nonpartners.json` or the `config/ig-watch-raw/*.json` reads.
- **Coupon page** = a Wethrift, SimplyCodes, Dealspotr or promocodes.com page found by search (PROSPECTS, or this run).
- **Program** = an app signature in the home-page source (UpPromote, GoAffPro, Simple Affiliate, Awin, Solid Affiliate) or a /pages affiliate page. Our own records are cited by file.
  - `HQ-nov12` = `config/hq-applyList-nov12.json`
  - `OCT31` = `docs/research/brand-candidates-oct31.md`
  - `TNT-nov12` = `docs/research/tnt-code-list-nov12.md`
  - `ANSWERS` = `docs/ANSWERS.md`

## (A) Bigger brands with real demand (30)

| # | Brand | Host | Sells (count) | Affiliate status | Popularity evidence |
|---|---|---|---|---|---|
| A1 | The Mahjong Line | themahjongline.com | 165 items: tiles ~64, mats ~18, racks ~9 (biggest tile catalog among non-partners) | Affiliates only with its own instructors (owner). The site shows a "TML Ambassador" page, GoAffPro and ShopMy product links (OCT31, PROSPECTS) | **AC++** ("mahjong line discount code" is #2 in the generic top 10). Dallas pioneer (D Magazine). La DoubleJ collab (PaperCity). Garden & Gun |
| A2 | The Mahjong House | themahjonghouse.com | 131 items: tiles ~40, mats ~68, racks ~7 | **Declined us Nov 11** (PROSPECTS table b; owner). UpPromote script still on the site | AC: code. Wethrift and promocodes.com pages. Sold at Anthropologie (racks) and on Faire. IG watch (Dec 15 gift-guide post) |
| A3 | Sunday Mahjong | sundaymahjong.com | 88 items: tiles ~16, mats ~15, racks ~10 | None found (OCT31, Dec 10, and today's home page) | **AC++**. TNT 6. Owner's favorite. Whole line already allowed in FYM |
| A4 | Ozark Mahjongg | ozarkmahjongg.com (Wix) | Unknown count (Wix, no products.json). Mats, tiles (Winslow 1920, waitlist), racks, trays | **No program** (owner). Today's home page: the "awin"/"ambassador" hits are Wix code (e.g. "dr*awin*g"), not a program | **AC++** (strongest non-partner code demand). TNT 1 (Winslow 1920 Noir). IG watch. Whole line allowed |
| A5 | Mahj Tile Haus | mahjtilehaus.com | 63 items: tiles ~11, mats ~17, racks ~4 | Own form at /pages/become-an-affiliate (seen today). No reply to several tries (PROSPECTS b). The owner now says to bring them in | "mahjong tile haus discount code" shows under "mahjong tiles discount code". 675 reviews (OCT31). TNT 1. IG watch |
| A6 | Mahj & Co | mahjandco.com | 90 items: tiles ~16, mats ~16, racks ~2 | **Awin, 5%, 30-day cookie** (merchant 131363; PROSPECTS, plus an Awin script today) | **AC #1** ("mahj & co discount code"). Also in the generic "mahj discount code" top 10 |
| A7 | Haute Mahjong | hautemahjong.com | 24 items: tiles ~6, mats ~9, racks ~3 | None found. Owner: **email before bringing them in** | **AC #1** code. Thingtesting brand listing. Launched Jul 2026 |
| A8 | Luxe Mahjong | luxemahjong.com | 41 items: tiles ~11, mats ~9, racks ~4 | UpPromote ambassador program, **paused until January** (Leah, Nov 10; PROSPECTS b). Script still on the site | AC: code. Wethrift and Dealspotr pages. TNT 1. Watch list ("Luxe") |
| A9 | Bama Mahj | unknown host (Wix) | Unknown | "No paid affiliates" (ANSWERS Oct 31). Simple Affiliate app on the site (PROSPECTS) | **AC++** ("bama mahj discount code" is in the generic top 10) |
| A10 | Amore Mahjong | amoremahjong.com | Unknown (not readable here) | Applied Oct 17, followed up Nov 6, no answer (PROSPECTS b) | **AC #1** code |
| A11 | Mod Mahj | modmahj.com | Unknown | Refersion, applied Oct 9, 15% (PROSPECTS b) | AC: code. Wethrift page |
| A12 | Lucky Daughters | luckydaughters.com | 47 items: tiles ~5, mats ~19, racks ~6 | None found | Two code completions. Thingtesting feature. TNT 2 |
| A13 | Tala Mahj | talamahj.com | 39 items: tiles ~7, mats ~12, racks ~4 | **ShopMy brand program** (/pages/affiliate-program) | AC: code. In her ShopMy favorites. Named in a gift guide (Bam Good Time) |
| A14 | Bougie Mahjong | bougiemahjong.com | 144 items: mats ~96, racks ~16 (tile sets are listed under other titles; 16 tile sets on Dec 10) | None found. Contact form outreach blocked Dec 22 (DESK) | AC: code (also "reviews" and "etsy"). TNT 1. IG watch. Allowed in FYM |
| A15 | That Mahjong Moment | thatmahjongmoment.com | 49 items: tiles ~20, mats ~14, racks ~5 | **Simple Affiliate** (/pages/affiliate-signup; seen today) | Code completions in a generic probe. TNT 1. Etsy reviews point buyers to the site |
| A16 | My Mahjong Trove | mymahjongtrove.com | 125 items: tiles ~67, mats ~18, racks ~31 | **GoAffPro** (mymahjongtrove.goaffpro.com; seen today) | AC: code. Wethrift page |
| A17 | Mahj Days | mahjdays.com | 146 items: tiles ~67, mats ~35, racks ~23 | **UpPromote** (PROSPECTS) | AC: code (also "reviews" and "tile review") |
| A18 | Woodlands Mahjong Society | woodlandsmahjongsociety.com (+ Etsy "Woodlandsmahjong") | 105 items: tiles ~16, mats ~21, racks ~10. Etsy: 35 items, about 2.8k sales | UpPromote on the site (HQ-nov12; core-script seen today) | IG @woodlandsmahjongsociety, about 12K followers (search snippet). TNT 3. Thingtesting listing. **NOT the brand the owner means** (see "Could not verify") |
| A19 | Mahjong Row & Co. (former partner) | mahjongrowandco.com | 41 items: tiles ~12, mats ~15, racks ~11 | Former partner, now dropped. **Mats may be matched in FYM. No albums, no tiles in FYM, no code** (owner) | Thingtesting and Modern Retail press. First run sold out in 2 weeks |
| A20 | Merit Mahjong | meritmahjong.com | Unknown (not readable here). Premium tiles, racks, mats (e.g. Starry Night mat, Vintage Blue tiles) | **Said no affiliate program** (Brooke, Dec 22; ANSWERS). They welcome us including their pieces | Fort Smith AR. Pre-orders sell out (search) |
| A21 | Rack It! Mahjong | rackitmahjong.com | Unknown. Mats, tiles, racks | **Declined** (UpPromote offer inactive, Nov 9; PROSPECTS b) | TNT 2 (Kyoto Dreams + 1) |
| A22 | Dear Mahjong | dearmahjong.com (+ Etsy) | Unknown. Custom UV-printed tile sets ($285 on Etsy) | **Waitlist**, UpPromote, opens 2027 (TNT-nov12) | Named as missing in the TNT code-list comments. Thingtesting listing |
| A23 | Fun Fun Mahjong | funfunmahjong.com | 12 items: tiles ~2, racks ~2 (sets under other titles) | **UpPromote, 10%**, af.uppromote.com/umzcik-1a/register (TNT-nov12) | Readers already ask for albums (Jade Garden x2, Golden Harvest) |
| A24 | Mahj & Moon | mahjandmoon.com (+ Etsy MahjandMoonCo) | 122 items: mats ~115 | None on the site. ShopMy via Etsy | 114 mats already in FYM. Deep mat line |
| A25 | Lucky Bam | luckybam.com | 86 items: tiles ~10, mats ~20, racks ~14 | None found | Two code completions |
| A26 | Mah Jongg Maven & Games | mahjonggmaven.com (WordPress) | Unknown count (not Shopify). Custom/personalized tiles, accessories | **Solid Affiliate** WordPress plugin on the site (seen today), so a program exists. The signup URL was not checked | SimplyCodes page (5%). Named as missing in the TNT comments. IG @mahjonggmaven is in the IG watch reads |
| A27 | Jonathan Adler | jonathanadler.com | Unknown. Luxury sets at $695 (Eden, Basketweave). Michaels collab set and mat | Unknown (probably a network program; not checked) | Modern Retail. Bloomingdale's. TNT 1 (Michaels mat) |
| A28 | Haus of Charleston | unknown host | Unknown | UpPromote, no public signup. Emailed Nov 9 (PROSPECTS b) | AC: code |
| A29 | Simply Mahj | simplymahj.com (Wix) | Reseller of partner brands (OMM, Mini Mahjer, PLM, Bespoke) | GoAffPro /affiliates page (instructors and ambassadors) | AC: code (also "reviews") |
| A30 | Linda Li (Amazon) | Amazon | Tile sets with racks | Amazon Associates only | Most-cited "editor's choice" in 2026 roundups. Reddit mentions (second-hand) |

## (B) Boutique or smaller shops (51)

| # | Brand | Host | Sells (count) | Affiliate status | Popularity evidence |
|---|---|---|---|---|---|
| B1 | May Mahjong | maymahjong.com | 74 items (Dec 10): 11 tile sets, 12 mats | UpPromote (PROSPECTS) | AC: code |
| B2 | Mahjong Foundry | themahjongfoundry.com | 35 items (Dec 10): 24 mats, 9 tile sets | None found | AC: code |
| B3 | Mahjong Tile Club | mahjongtileclub.com | 16 items (Dec 10) | None found | AC #1 code |
| B4 | Mahj House Rules | mahjhouserules.com | 13 items: tiles ~3, mats ~1, racks ~2 | GoAffPro (mahjhouserules.goaffpro.com) | AC: code. She removed them Oct 20 (HQ-nov12) |
| B5 | Mahjong Along With Me | mahjongalongwithme.com | 250+ items (Dec 10): 41 mats | UpPromote | AC: code. TNT 2 |
| B6 | à la Mahj | alamahj.com | 11 items (Dec 10): 6 mats | GoAffPro + UpPromote (HQ-nov12) | AC: code. Wethrift page. On the T&T partner list |
| B7 | Betty June & Jeannette | bettyjuneandjeannette.com + Etsy | 93 mats (Dec 10) | None. ShopMy via Etsy | Her favorite (brand-watchlist). IG watch (Dec 8-9 reels) |
| B8 | House of Hearts Studio | houseofheartsstudio.com (Wix) | Artist vegan-leather mats (count unknown) | None ("No code" label) | AC: code. Whole line allowed |
| B9 | Tales of Mahj | talesofmahj.com (WooCommerce) | Unknown. Limited-edition sets | GoAffPro loader (portal not found) | SimplyCodes page (10%) |
| B10 | Where the Winds Blow | wherethewindsblow.com | Unknown. Sets and gifts since 2000 | None found | SimplyCodes page. AC: coupon |
| B11 | Birdsong Mahjong | birdsongmahjong.com | 7 items (Dec 10) | None found | AC: code |
| B12 | Hutch & Nook | hutchandnook.com | 9 items: mats ~9 | None found | AC: code. TNT 1 (Amazon). IG watch |
| B13 | American Mahjong Society | amjsociety.com | 16 items (Dec 10): card + accessories | UpPromote | AC: code |
| B14 | Mary Grace Mahjong | marygraceco.com | Unknown. Tile sets, gifts | GoAffPro | Wethrift page |
| B15 | The Merry Mahjong Co | themerrymahjongco.com | 33 items (Dec 10): 14 mats, 5 tile sets | UpPromote | Wethrift page. Thingtesting listing |
| B16 | Mahj All Day | mahjallday.com | 27 items (Dec 10): 13 mats | None found | Dealspotr page |
| B17 | Mahjongg Novelties | mahjonggnovelties.com | 15 items (Dec 10) | None found | Dealspotr page |
| B18 | Americana Mahj | americanamahj.com | 27 items (Dec 10): 11 tile sets, 8 racks | None found | Wethrift page |
| B19 | The Mahj Lounge | mymahjlounge.com | 27 items (Dec 10) | None found | Wethrift page |
| B20 | Darling Mahjong | darlingmahjong.com | 44 items (Dec 10): 42 mats | None found | Local searches only |
| B21 | The Mahjong Closet | themahjongcloset.com | 22 items (Dec 10) | None found | Wethrift page |
| B22 | Mahjong Made Chic | mahjongmadechic.com | 35 items (Dec 10): 17 mats. Relaunched Dec 2 | None found | TNT 1 (Leopard Luxe) |
| B23 | Silk Mahjong | silkmahjong.com | Made-to-order mats (count unknown; not Shopify-readable) | None found | TNT 1. Allowed in FYM |
| B24 | Four Winds Social | fourwindssocial.com | 3 items live: mats ~2 | Ambassador program (OCT31) | TNT 4 (3 recs + Wild Nights) |
| B25 | Mahjong Curio | mahjongcurio.com | Tiles, mats, racks (WooCommerce) | None found | Trustpilot page, plus "is it legit" searches (a red flag) |
| B26 | Mahjong Moxie | mahjong-moxie.com | 7 items (Dec 10): tables at $2,750+ | None. "BBC doesn't work" (TNT-nov12) | IG watch. 2 mats allowed |
| B27 | Golden Pond Mahjong | goldenpond.shop (Wix) | Unknown | **GoAffPro now installed** (Dec 10, PROSPECTS b) | TNT 2 (Parlor, On Golden Pond) |
| B28 | It's a Mahjong Life | itsamahjonglife.com | Unknown | No program yet. Emailed Nov 8 (HQ-nov12) | TNT 1 (Lowcountry Horizon). Thingtesting listing. Allowed in FYM |
| B29 | Mahj à la Mode | unknown host | Unknown | UpPromote, registered Dec 3, under review | No code completion |
| B30 | Mahj Diva | unknown host | Unknown | **Declined**: no program (Simone, Nov 12) | Not checked |
| B31 | The Daily Cheer | thedailycheermahjong.com | Unknown. Luxury sets | **UpPromote, 8%** (TNT-nov12) | On the TNT code list |
| B32 | Southern Sparrow | southernsparrow.com | Unknown | ShopMy/LTK, no application needed (TNT-nov12) | On the TNT list |
| B33 | Call for Mahjong | callformahjong.com (Wix) | Unknown. Sets (Wondrous Place, Poppy, La Dolce Vita) | GoAffPro installed, no public signup | On the TNT list |
| B34 | Mardijong | mardijong.com | Unknown | UpPromote, **paused** | Named as missing in the TNT comments |
| B35 | Dot Crak Bam Boom | dotcrakbamboom.com | Unknown | UpPromote link on the site (HQ-nov12) | On the T&T partner list (BBC code) |
| B36 | Mahj by Lori | mahjbylori.com | Unknown | UpPromote (HQ-nov12) | On the T&T partner list |
| B37 | Mahj & Me | mahjandmemats.com | Unknown. Mats | UpPromote (HQ-nov12) | On the T&T partner list |
| B38 | Tyler Mahj Club | tylermahjclub.com | Unknown. Chinoiserie Charm tiles | None seen (HQ-nov12) | On the T&T partner list |
| B39 | Gaga For Color Designs | gagaforcolordesigns.com | Unknown | None seen (HQ-nov12) | On the T&T partner list |
| B40 | Rebecca Illustrated | rebeccaillustrated.com | 250 items (mostly paper goods): about 11 mats, tile set "The Charleston Set" | ShopMy at 15% (ANSWERS) | TNT 2. IG watch (@rebecca.illustrated) |
| B41 | Mary Benson Art | marybensonart.com | 225 items (mostly art): Hydrangea/Tulip tiles, mats, racks, bundles | No program (ANSWERS: "bring the rest in") | Not checked |
| B42 | Isabel Harte | isabelharte.com | 23 items: 2 cushioned mats, minaudière | Unknown | Host is on our allowlist, so it was looked at before. No other evidence |
| B43 | Chop Suey Club | unknown host | Unknown. Translucent "jelly" tile sets | Unknown | Apartment Therapy "8 prettiest sets" 2026 |
| B44 | Crisloid | crisloid.com | Hand-painted sets (e.g. Woodland, sold out) | Unknown | Long-standing maker; Faire reviews |
| B45 | Verve Culture | verveculture.com | Wooden sets (Chinese style) | Unknown | Many museum and gift-shop retailers |
| B46 | Brouk & Co | unknown host | Onyx set, $150 | Unknown | Named in a 2026 gift guide |
| B47 | AERIN x Julia Amory | aerin.com | Enzo travel set | Unknown | Designer collab |
| B48 | Trail East Studios | unknown host | Art mats | Unknown | Named in a 2026 gift guide (mats from the owner's art) |
| B49 | Mahstead | unknown host | American mahjong brand, founded 2026, Dallas | Unknown | Search snippet only |
| B50 | ModJong | via destinationpsp.com | 160-tile acrylic set + display box | Unknown | Retail listing only |
| B51 | Start With Mahjong | unknown host | Unknown | "Founding Affiliate Partner" Tally form (search) | Search only |

## (C) Etsy-only or tiny (31)

| # | Brand | Host | Sells | Affiliate status | Evidence |
|---|---|---|---|---|---|
| C1 | Haus of Tiles ("House of Tiles", H-A-U-S) | **no store found** (Oct 31 and today) | Mats (Dapplefield, Fieldmark) | None | TNT 3. She picked it to "bring in now" (Oct 31), but no shop can be found |
| C2 | Piper Chase Studios | Etsy | 40 mats (Oct 31) | ShopMy (Etsy 6%) | TNT 1. IG watch |
| C3 | Mahjpod / MahjPOD | Etsy | Mats | ShopMy (Etsy) only | TNT 4 |
| C4 | Pearly Gates Designs | Etsy/unknown | Mats | Unknown | TNT 2 |
| C5 | The Tile Style | unknown | Unknown | Unknown | TNT 2 |
| C6 | Mo Mahj | unknown | Unknown | Unknown | TNT 2 |
| C7 | Two Sparrows | unknown | Unknown | Unknown | TNT 1 |
| C8 | RosehillMahj | Etsy | Mats | ShopMy (Etsy) | TNT 1 |
| C9 | Sunshine Mahjong | unknown | Unknown | Unknown | TNT 1 |
| C10 | The Mahjêre | unknown | Unknown | Unknown | TNT 1 |
| C11 | BoldMoveMats | Etsy | Mats | ShopMy (Etsy) | TNT 1 |
| C12 | Paperie and Panache | Etsy | Mats | ShopMy (Etsy) | TNT 1 |
| C13 | St Clare | unknown | Unknown | Unknown | TNT 1 |
| C14 | ArtsyMahjong | Etsy | Mats | ShopMy (Etsy) | TNT 1 |
| C15 | Focus Mahjong | unknown | Unknown | Unknown | TNT 1 |
| C16 | Wanda Viola Designs | unknown | Unknown | Unknown | TNT 1 |
| C17 | Eliza Lacey | unknown | Unknown | Unknown | TNT 1 |
| C18 | CamillesFields | Etsy | Mats | ShopMy (Etsy) | TNT 1 |
| C19 | Dr Mahj | unknown | Mats (Christmas Maximalist) | Unknown | TNT 1 |
| C20 | Kim Hovell | unknown | Unknown | Unknown | TNT 1 |
| C21 | MahjSquadDesigns | Etsy | Chinoiserie mats | ShopMy (Etsy) | Listings with 832 and 2,642 favorites. **Check whether this is partner Mahj Squad's Etsy shop before adding** |
| C22 | HeirloomMahjong | Etsy (US) | Mats | ShopMy (Etsy) | Search only |
| C23 | TheMahjAtelier | Etsy (UK) | Mats | ShopMy (Etsy) | Search only. UK shipping |
| C24 | Maison Mahjong (Etsy, TX; not partner Maison Mahj) | Etsy | Luxury mats and accessories | ShopMy (Etsy) | On Etsy since 2026 |
| C25 | Tea Time Mahjong | Etsy | Sets and accessories | ShopMy (Etsy) | Search only |
| C26 | MahjongChill | Etsy | Unknown | ShopMy (Etsy) | On Etsy since 2026 |
| C27 | MahjongLab | Etsy | Large tiles | ShopMy (Etsy) | Search only |
| C28 | Hanami Paper Atelier | Etsy | Custom UV acrylic tiles ($60 sale) | ShopMy (Etsy) | Over 7,000 shop reviews (the largest Etsy review count seen) |
| C29 | Feltectors | Amazon | Budget felt/neoprene mats | None | She chose "later" (Oct 31) |
| C30 | Printerval | marketplace | Mats | None | TNT 1 (unnamed mat). Print-on-demand, low fit |
| C31 | GUSTARIA / TIASUSAN (Amazon) | Amazon | Budget tile sets | Amazon only | Recurring "budget pick" in 2026 roundups |

## Owner facts applied
- Mahjong Row & Co.: no longer a partner. Its mats can be matched. No albums, and its tiles stay out of FYM.
- The Mahjong Line: affiliates only with its own instructors. The owner wants it in FYM as a destination (mats and racks may earn later), with no albums for its tiles.
- The Mahjong House: declined. Merit Mahjong: no program. Ozark Mahjongg: no program.
- Haute Mahjong (and really every brand) gets an email before being added. Mahj Tile Haus ("Maj Tile House") can now come in.

## Could not verify
- **"Woodland Mahjong" (her brand) was NOT found.**
  - Every search ("Woodland Mahjong", "woodlandmahjong", "woodland mahj", Etsy, Instagram) led to Woodlands Mahjong Society (the Nutcracker brand she ruled out), Crisloid's sold-out "Woodland Mahjong" set, or woodland-themed listings.
  - woodlandmahjong.com is blocked from this session, so it could not be checked.
  - No site or Instagram is given. She should share a link or handle.
- **Blocked hosts.** WebFetch and curl were blocked for every host outside this session's allowlist, including:
  - Thingtesting, Modern Retail, PaperCity, birdbamcheer.com/brands, mahjongcompare.com/brands, themahjlist.com, themahjmarket.com, Lara's Mahjong Edit and the birdbam.app gift guide. Those directories probably name many more brands.
  - Counts for most group B and C brands are therefore "unknown" or from the Dec 10 file.
- Instagram follower counts were not read, apart from one snippet (Woodlands Mahjong Society, about 12K).
- Facebook groups were not searched live. The TNT counts come from the repo only.
- The Merit Mahjong, Amore, Mod Mahj, Rack It and Daily Cheer catalogs were not readable (hosts not allowed).
- Hosts were not found for Chop Suey Club, Brouk & Co, Trail East Studios, Mahstead, Start With Mahjong, Haus of Charleston, Bama Mahj and the TNT-only names in C4-C20.
- Left out as not mahjong-goods brands: Happy Yellow Paper Co., Color & Pour (both on HQ-nov12), Noble Collection, LoveShackFancy (OMM collab only), and luxury houses (Hermès, LV, Ralph Lauren).
