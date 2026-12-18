# Find Your Mat-ch: split the app before it outgrows itself (Main, Fri Dec 18 2026)

Her ask (11:21am): "the app has a sizing issue ... it basically needs to be divided so that it will load correctly as we get more catalogs in ... we specifically held back these big libraries because ... it would exceed the limit of the app ... let's think about that right now while we have usage. After you finish the albums."

## Where it stands today (measured on the live build 1.25.26)
- The page loads ONE index.html of 5.3 MB. 4.3 MB of it is the catalog itself (one object `D`): 2,499 mats (2.0 MB), 459 tile sets, 463 tile entries, 391 racks, plus ordering lists that grow with every mat.
- Photos are already split (Dec 7 load-time fix): 269 small photo files (~300 KB each), fetched only when needed. Mat rankings (rk.json, ~1.6 MB) load right after the first screen.
- Biggest brands in the app now: Let's Be Besties 609, Splash 124, Mahjong by SI 121, Mahj & Moon 112.
- Full catalogs waiting outside: Splash of Color ~2,200 products, Mahjong by SI ~2,300 products (both include non-mats).

## The limits we will hit, in the order we will hit them
1. **Phones.** Every visitor downloads and unpacks the whole 4.3 MB catalog before the first card draws. Each 1,000 mats adds about 1.4 MB to that, plus more ranking data. Bringing in Splash + SI in full roughly doubles it: slow on phones long before anything "breaks".
2. **jsDelivr's 20 MB file limit.** The build gate already stops at 15 MB for the page file. At today's ~1.4 KB per mat that is roughly 7,000 more mats, but rankings grow faster (tile sets x mats).
3. **jsDelivr refusing the repo.** The app is served from the same 8 GB repo as everything else; first fetches of new files already come back "package size" 403 sometimes (system-failures-2026-12-06).
4. **The build workspace.** The repo is 8 GB on a disk with ~1.5 GB free. Bigger releases run out of disk mid-build.

## The split (what changes)
1. **Catalog by brand.** index.html keeps only the app, the tile sets, the racks and the mats the first screens need (each set's top picks). Every brand's full mat list moves to its own file (`mats/<brand>.json`), fetched when a shopper opens that brand, searches, or a match needs it. A new big catalog then adds one file that nobody downloads unless they use it.
2. **Rankings by tile set.** One small rankings file per tile set (`rk/<set>.json`, top picks only) instead of one 1.6 MB file. Picking a set fetches one small file. Grows with sets, not sets x mats.
3. **Search index.** One small names file (name, brand, file) so search finds every mat, including search-only big catalogs, without loading them.
4. **Its own small home.** The built app and its photo files move to a small separate repo (app files only), so jsDelivr serves a small package and the build no longer needs the 8 GB tree.
5. **Budgets in the gate.** FAIL a release if index.html > 1.5 MB, any single file > 5 MB, or the first screen downloads > 2 MB; WARN at 70%. Today's 15 MB gate stays as a backstop.

Shopper-facing: nothing changes in how the app looks or works (same doors, swipes, cards, filters, share card). It should open faster.

## Big catalogs (her rules, unchanged)
Splash, Mahjong by SI, Let's Be Besties, Mah Jongg Maven stay capped in suggestions and search-first ("if it matches, it's got to really match"). The split only makes room; it does not mean bringing everything in. She has said she doesn't want all of Splash's mats.

## How it gets built and shipped
- Build on the preview switch that already exists (site-app/live.json on fym-site-preview): the old build stays one change away, so rollback is instant.
- Gate + independent QA at 390 and 1440, both doors, colour filter, zoom, share card with late-loaded photos, Mat Gallery and the website copy (all three places).
- Order: (1) rankings by set, (2) catalog by brand + search index, (3) budgets in the gate, (4) move to the small app repo. Each step ships on its own.
- This is several sessions of engineering; it runs on Opus in a fresh build session, not in Main's long chat. The daily FYM auto-release keeps running on the old layout until step 2 ships, then switches.

Needs from you: nothing.
