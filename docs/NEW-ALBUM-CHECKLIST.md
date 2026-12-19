# New album: order of operations (Tiffany, Oct 26 12:46pm: "I can't be the one who's expected to remember all these things")
> **Start here: the Album Playbook doc https://claude.ai/artifact/14oGH3ovycd2xMgrHbodJZ is the order of operations Tiffany sees and edits (Nov 8). This file is the go-live detail.**

Run this list top to bottom the day an album goes live. Every item is Claude's job unless marked YOU. Tick each one in the album's HQ Albums row (hq/albums) and log in docs/ANSWERS.md.

## 0. FIRST, before anything goes to Tiffany (Tiffany Nov 7 8:13pm; gate [165])
- [ ] **Tile set fully built in Find Your Mat-ch first: tile photo, back colour / walls, colours, before the album goes to Tiffany. Her matches come after the album.** She judges mats in FYM's Table view, so the set needs walls: add its back box to config/tableview-back-boxes-nov07.json (box inside one real back, by eye; solid / pattern / sprite), run `python3 builder/table_view/back_colors_nov07.py <build> --sheet out.jpg` and LOOK at back | wall. Unclear back = `_needs_eye` with the photo, never a guess. Map the album in config/album-fym-sets.json. `builder/fym_gate.py` [165] fails while an album set (colour card or site/livepatch/*album*/) has no walls.

- [ ] **Tiles & Tablescapes recs, EVERY album, swipe book or not (Tiffany Nov 8 12:57pm: "I don't want to have to ask for the tiles and tablescape stuff... why does that stuff get missed every single time?").** Search the TNT group for the set name, colourway and brand; read the WHOLE post (every slide, full caption). Save `config/tnt-recs.json` sets.<set> {scanned, source, recs[]} even when nothing is found. Allowed recs LEAD the album, labelled "TNT rec · mat · brand". Code-enforced: `scripts/albumcard/gen2.py` refuses to render album cards for a set with no TNT record (`scripts/checks/tnt_check.py`), and the front-door hook lists every album set still missing one.

## 1. Before it's live
- [ ] **About 40 matches to start, where possible (Tiffany Dec 19 2026 12:53pm: "The last few albums have only been started with about 20 mats, that's not enough. They should all have around 40 ish matches to start where possible. Be sure Etsy and Amazon mats are considered as well.").** The first review round carries about 40 match cards, not 20. The candidate pool includes Etsy and Amazon mats alongside partner brands (non-partner rules for Mat Gallery and Find Your Mat-ch are unchanged; this is about album candidates). Fewer than 40 is fine only when the set truly has fewer real matches: say so on the review card with the count considered.
- [ ] **Before Claude picks (code-enforced; NO swipe books since Nov 8: Claude picks, she reviews on the review page, Album Playbook):** colour card built (config/colorcards.json / assets/colorcards/<set>/), TNT recs searched and saved in config/tnt-recs.json, book built from the WIDEST pool (full FYM catalog, measured colour shares) with FYM photos; `python3 scripts/swipe/book_gate.py <book>` = PASS (build_book.py / finish_patch.py refuse otherwise).
- [ ] **Colour pieces and faces (Tiffany Dec 10, Goat review: "I have mentioned this but it does not seem to take").** The album makes the COLOR CARD at creation, then the DATING-PROFILE CAROUSEL (it has its own colour-wheel graphic) once the album is complete. The large colour-WHEEL card is RETIRED: do not build it, show it on the review card or put it on the album page. Face picks are the GENERAL tile with a generic label ("Flower coin dots", not "9 dot flower coin"; "Flowers", not "pink flower"; show a range of flowers where possible); only a tile with its own graphic keeps its name (e.g. "1 Bird Bam").
- [ ] **Review page on HQ Albums, EVERY round (Tiffany Dec 10 10:53am: Year of the Goat round 2 was sent but never showed on her HQ Albums tab; it went to hq/now only).** The same run that SENDS or REPUBLISHES a review page (round 1, 2, any round): (1) records review.url + review.sent / review.round<N>_sent in config/album-records/<set>.json; (2) adds or updates that album's row in HQ doc hq/albums rows[] {name, link, need, date, you:true} AND its items[] entry {stage "review-sent", round, set, link}, with rowsAt + updatedAt = now (`python3 scripts/albumreview/hq_albums.py plan <set>` prints both); (3) `python3 scripts/albumreview/hq_albums.py mark <set> --version <hq/albums version>`. Enforced: album_gate [10g] "review page not on HQ Albums" (front door + rebuild sweep).
- [ ] **No 'neoprene' or 'leatherette' in any title, ever (Tiffany Dec 10 2026, Goat round 2: "Don't ever put the words 'neoprene' or 'leatherette' on the title").** Card titles, album page captions/alt/SEO/schema, social captions and Find Your Mat-ch display names. Code-enforced: shortname.py scrubs every card title, gen2.py refuses one that still has them, album_gate [8m] fails the album (`python3 scripts/checks/material_words.py <set>`). The brand's listing name stays only as data (spec `product_name`).
- [ ] **Every mat card shows the zoomed-in view (Tiffany Dec 10, Goat):** small photos get the brand's full-size photo, not the whole-mat fallback; a photo that is already a close crop is shown whole (spec `zoom: 1.0`).
- [ ] **'Tiles ready in Find Your Mat-ch' is only Done when the LIVE app has the set** (Tiffany Dec 10 11:38am): the review page reads scripts/checks/fym_live.py, never the config mapping.
- [ ] Her card order saved (order page) and her yes on the cover.
- [ ] Album page built + warmed on jsDelivr; color card first (doc 86b).

## 2. Go live (same hour)
- [ ] Album page published on Squarespace; curl 200; title/SEO set.
- [ ] **Dating-profile carousel ON the album page (Tiffany Dec 11 10:14pm, Goat launched without it).** When the carousel is approved, the SAME turn runs `python3 scripts/albums/add_carousel.py <codeblock.html> <launch-key> "<Set>" <sha>` and the block is re-pasted. The album ledger reads it from the live page (alt "<Set> dating profile, slide N"); the rebuild front door shows `ALBUM ALARM: <album>: CAROUSEL MISSING` on every message until it is there. A block staged before the carousel was approved is not finished.
- [ ] /mahjong-tile-matches: album tile added at the top (newest first).
- [ ] Its color pages (e.g. /brown-mahjong-tile-matches) list it.
- [ ] **/links "latest album" card:** scripts/covers/holiday/links_build.py → `NEWSET=(slug, name, brand, 'Our latest album, now available · code MAHJMATCH')`, add `assets/links/v2/feature-<slug>.jpg` (896x492) + `album-<slug>.jpg`, put the album first in links_pop.json, rebuild, pin + warm jsDelivr, paste the /links code block (Squarespace page "Mahj Squad Discount Code (Copy)", url /links). Find Your Mat-ch stays FIRST, the album card second. (Tiffany Nov 23 7:45pm: on every album launch day also re-check the IG bio, the homepage FYM showcase and the /links order: FYM > Holiday/seasonal > discount code > partner brands > tile albums > ShopMy last.)
- [ ] Find Your Mat-ch: the set's `album` link points to the new page; tile photo = album photo (canon_tiles.py); gate + QA; publish to artifact AND website copy.
- [ ] The brand's guide page (/<brand>-discount-code): album link added to its albums section. EVERY album of that brand is featured there (Tiffany Dec 3 2026 12:16pm); content edit only: keep the page's date, no indexing request needed for it.
- [ ] Google: request indexing for the album page (+ the brand page if changed).
- [ ] HQ Albums tab: stage → live.

## 3. Social (Planoly; reminders = one key line first, full steps sent in chat)
- [ ] Instagram row (doc 89 Rule D): intro carousel → "It's a mat-ch!" → reel (album cover as reel cover). Every slide also to stories, brand @tags + Tag people + collaborator invite.
- [ ] Story with a link sticker to the album.
- [ ] Pinterest: album pins queued (docs/PINTEREST.md).
- [ ] Facebook group announcement (doc 82 format): EVERY album cover as its own photo (each album gets its moment), plus a Find Your Mat-ch screenshot/promo graphic of the set in the app.
- [ ] A separate Find Your Mat-ch tie-in post (group + IG/FB Page): the set in the app, "try it in Find Your Mat-ch" (Tiffany Nov 3 2:15pm: don't make her ask for every marketing angle).
- [ ] Album "now available" wording swapped everywhere the old album said "coming".

## 4. People who asked
- [ ] Album-request contacts for this set get the "your album is live" email (Squarespace automation; doc 54).
- [ ] **"New albums are live" email to All subscribers (the homepage "Get New Matches First" signups)** the same day: template `new-albums` in site/email/build.py (Tiffany Nov 3 1:59pm: Brownstone Bloom went live and no email went out). Build it as a Squarespace campaign; once she has approved the template, Claude sends (docs/EMAIL.md). Batches (e.g. holiday albums) = one email. The album launch is NOT done until this line is checked and logged in HQ.

## 5. The album it replaces
- [ ] The previous "latest album" card leaves /links (it stays in the album strip).

- Holiday sections (Nov 4 QA): after any holiday-section paste run `python3 scripts/checks/holiday_numbering.py` (numbering continues the section's own numbers, section not inside .mm3-faq, holiday style present). Hummingbird/Sunday Sets: un-hide #hummingbird on /holiday-mahjong-matches at launch.

- [ ] **Go-live WEEK assigned** in config/album-launch-slots.json BEFORE anything goes live (one album a week, Tiffany Nov 10). Page stays hidden until then; launch kit dated for that week. Gate [10c].

## SOCIAL KIT + LAST STEP (Tiffany Nov 11 3:18pm; Album Playbook steps 11b + 11c)
- [ ] (1) Catalog carousel: posted FIRST. Planoly draft + every-slide story + FB Page. Record launch_kit.carousel_planoly_id.
- [ ] (2) MIDDLE POST (Tiffany Dec 8 12:00pm: "there's always going to be a carousel post with a cover card [the dating profile], and there's going to be a middle post, which could be a single card or it could be a second carousel... some sort of highlight about that set"). Every album gets one, built WITH the carousel, different from the other albums' middles (top-8 grid, top-4/top-3 Table view, all-OMM-matches carousel = scripts/social/middle/omm_matches_carousel.py). Lives in assets/social/<key>-launch/middle/ (or grid-v2/, top4/, top3/). GATE: scripts/checks/launch_row_check.py <key> fails without it. Older note: "It's a mat-ch!" single-brand share card: tiles + one partner mat, made for that brand to reshare (Britt Mills reshared one). REDESIGN it: no circle-in-circle. Record launch_kit.share_card_planoly_id.
- [ ] (3) Reel built in Canva as far as Claude can take it: every image in its own Canva folder (like Juniper), slides in order, several music suggestions. Record launch_kit.canva_reel_id, canva_folder_id, music_ideas[].
- [ ] LAST: message Tiffany "the <album> reel is ready to finish" only when everything above is done. She finishes the reel while Duet Claude checks every other step before go-live. Record launch_kit.reel_finished_at + duet_checked_at. The Album Calendar shows each of these as its own step.

## OMM albums: no tile pick (Tiffany Nov 24 1:13am)
Oh My Mahjong albums use the OMM tile pile photo as the tile image. Never send her a tile-pick sheet for an OMM set: start the album the moment the set is announced.

- [ ] MASCULINE SET? (Tiffany Nov 30 1:13pm) If the set has masculine tones (wood, navy, forest/hunter green, brown, plaid; tortoise only when the faces are masculine, e.g. Beaumont), add it to /blog/best-mahjong-sets-for-men (tile-pile photo, shop link first, price with MAHJMATCH) AND its album to the "My masculine tile match albums" section there + /masculine-mahjong-tile-matches. Pending now: Beaumont, Origami Timber, Hunt Club albums when they go live.

## After go-live: brand page link (Dec 4, from the OMM missing-albums miss, Tiffany Dec 3 9:53pm)
- The album's tile goes on its brand's code page (/<brand>-discount-code#albums) and the album count on that page is updated, then `python3 scripts/checks/brand_page_albums_check.py` must print PASS. The front door shows any live album missing from its brand page until it does. Colour albums have no brand page and are exempt.

## Album pages carry NO DATES, ever (Tiffany Dec 9 2026 3:10pm, permanent)
Her words: "No dates on album pages, permanently remove them so we don't have to keep up with them."
- Build every album page undated from the start: no launch date, no year ("Holiday 2026"), no "launches Thursday", no "preorder opens 11/26", no "New album" / "Available now" pill (the mm3-launch pill is retired), in the hero, intro, footer, FAQ schema AND the SEO description. Footer line is always "Shop <Set> at <Brand>. Save with code MAHJMATCH."
- Launch timing lives in the album ledger, HQ and social posts, never on the page.
- GATE before the page goes live and after every edit: `python3 scripts/checks/album_launch_wording.py` must print PASS (it fails on any date, year, launch wording or launch pill on any album page, including SEO and schema text). It is on the morning run in docs/HQ-CLEANUP.md.
- Older build scripts (site/livepatch/*-album-*/build_block.py) add an mm3-launch pill: do not copy that part.
