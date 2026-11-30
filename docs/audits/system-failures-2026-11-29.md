# System failures, Nov 29 2026

## Mat Gallery sync dry run stripped 939 rows from config/mat-gallery-extra-rows.json (commit 7ab6b1c9)
- Item fixed: rows restored from HEAD~2 plus the two Mahjong House rows.
- Why it got through: gallery_sync.py without --write rewrote the extra-rows file (dropping earlier sync rows) and I committed the working tree with it; the next gallery build showed 839 rows instead of ~1744 and was the only signal.
- Mechanical fix: gallery_sync.py dry run now writes the file back byte-for-byte as read.
- Check to add: build_v6 output row count must not fall more than 5% below the live gallery without --allow-drop (OVERDUE).

## Pause recovery (Tiffany 10:53pm: things turned off or changed during the Nov 25-29 pause must not be found a month later)
- Why it could slip: the pause list lived in one chat message; past one-shots, Black Friday wording and missed runs had no tracker.
- Mechanical fix: config/pause-recovery-2026-11.json, shown at the top of every message by front_door.py until each item is closed with proof.

## Starling + Lily in Find Your Mat-ch but not in the Mat Gallery (Tiffany 10:56pm)
- Fixed: Mat Gallery v13 live 11:45pm with both (FYM 1.23.3).
- Why: those two mats carry their photo INLINE in the app (MC["m/99000x.webp"]), not in a photo pack; builder/fym_fix_nov06/fym_photos.py only read packs, so gallery_sync skipped them as "no FYM photo" and printed only a count.
- Mechanical fix: fym_photos.py reads inline photos; gallery_sync.py now FAILS (exit 3) and names every FYM mat it can't bring into the gallery.

## Mon Nov 30 12:31pm: Brand Watch still showed Oasis + Starling as "launch today" after the 10am CT launch (Tiffany: "You knew that the launch for Oasis tiles was today, but you did nothing")
- Item: 6 OMM cards (Oasis, Starling, Beaumont, Lily, Sadie Jane, Serendipity) reworded to out now; the Starling card also carried the Oasis text and a starter-kit photo (fixed). Site block published 12:33pm.
- Why it got through: (1) gate [2] only checked the Coming soon section, so launch-dated items in This week never failed after their launch time; (2) the public /brand-watch page had not been published since Nov 24 11:06am: partner-watch runs since then updated the curated list and the HQ copy only ("preview publish denied" Nov 25), and nothing compared the live page to the list; (3) Main knew the launch time and had Chrome all morning and did not flip it.
- Mechanical fix: gate [2b] fails any visible item still worded as upcoming (or SOON) after its date + time; gate [8] fails when live.json is more than 3 hours behind the curated list. Both show on the front door on every message (brand_watch_gate --front) and block publishing.
- Root cause found 12:40pm: docs/BRAND-WATCH-RULES.md step 3 (written Nov 10) told every run to publish the claude.ai PREVIEW artifact, and the front-door "BRAND WATCH PAGE IS BEHIND" check compared the list only against that preview. When the website /brand-watch page started loading from live.json (Nov 20) nobody changed step 3 or the check, so runs reported "Brand Watch vNN" (the preview) while the website stayed on Nov 24. Main also took "v60 published" at face value in the pause recovery instead of reading live.json.
- Further fix: scripts/site_brand_watch.py now publishes the website page on every build (gate first; --no-publish for a dry look); rules step 3 rewritten; gate [8] on the front door.

## Nov 30 ~2:30pm: two Spools mats nearly went into FYM as Spools items (caught by Main before release)
- What: the Nov 30 partner sweep listed Spools "Purple Peacock Circle" and "Disco Dot with Simple Middle" as new Spools mats. They are Let's Be Besties designs sold on Spools through Shopify Collective (vendor Let's Be Besties, tag 'Shopify Collective'), and the LBB originals are already in FYM + the Mat Gallery. Seen only when the gallery contact sheet showed the same mat twice.
- Why it got through: the sweep and the adds scripts read title/price/images, never the listing's vendor or tags; the Noli June rule (Oct 31) lived only as a hand-typed SKIP list.
- Mechanical fix: builder/fym_fix_nov30b/adds1234.py (every later adds script is a copy) reads each item's /products/<handle>.js and refuses any listing tagged 'Shopify Collective' before it can enter the app.

## Nov 30 ~3:45pm: Gray Malin Getaway Dogs came in as a "new" mat (Tiffany: "you're supposed to split the double-sided mats... You've done this before")
- What: Bespoke changed the product's handle. The mat was already in FYM as two split square cards (Side A: Pool, Side B: Ski Lift) on the old handle; the sweep saw the new handle as a new product and 1.23.4 added a third, unsplit card (then hidden as 'photo is the artwork').
- Why: the sweep and adds scripts compare handles only; a renamed listing looks new, and nothing checks whether an existing same-brand item's page just died.
- Fix: 1.23.6 repointed both split cards to the new handle and hid the copy. Mechanical: adds1242.py (template for every later adds script) refuses a new item whose handle shares 85%+ of its words with an existing same-brand item whose page is gone, and says to repoint instead.

## Nov 30 ~5pm: Juniper's small tile photo was a scattered cut-out, Dandy's had a baked-in circle (Tiffany 4:57pm)
- Why: the small 'pile' thumbnail and the big photo are separate fields; album rule 3 (album photo = canon) was only checked on the big photo; Dandy's file was an old circle-cropped export.
- Fix: 1.24.6 (Juniper thumb from its album pile; Dandy = square inside the circle). Audit method (Playwright, % near-white pixels in each set's pile thumb) found only these among ALBUM sets; ~40 catalog sets use the brand's own scattered-on-white photo, which is their real photo. Next gate: fym_gate check that an album set's pile thumb comes from its album photo (OVERDUE).

## Nov 30 5:11pm: brand lock "not there", racks tonal, multicolour racks pink only
- Miss: 1.24.4's lock sat in the filter row under the deck; she looked in the tiles menu (Table view sheet) and above the deck. Racks scored 65% on the tile-back colour, so they copied the tiles (agate with green). Multicolour racks had a single pink cut-out.
- Why it got through: QA checked that the chip existed and clicked it by selector. Nobody walked her real path (brand menu, mat, deck) on a 390px screen, and nobody looked at rack picks across one mat's sets.
- Mechanical fix: /tmp/ui1248.py goes into builder/qa as fym_flow_brandlock.py. It walks brand menu → mat → lock → deck at 390px, screenshots each step, and prints the rack pick for every set of the locked brand on one mat. It runs before any FYM UX release (gate to-do on OVERDUE). TVD.mc now holds per-seat images for multicolour racks.

## Nov 30 ~5:50pm: two "1.24.8" builds
- Miss: the Find Your Mat-ch thread pushed its own 1.24.8 (stock + 24 products) off 1.24.7 while Main built a different 1.24.8 off the same base. Main's push was rejected, so nothing was overwritten. Main rebuilt its changes on top of theirs as 1.24.9.
- Why: no step checks the remote for the next free version before building.
- Mechanical fix: scripts/checks/fym_version_claim.py prints the next free version from origin and fails if the branch is behind. Every FYM release starts with it (pin scripts: OVERDUE to call it).
