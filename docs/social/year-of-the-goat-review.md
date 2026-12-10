# Year of the Goat launch kit: creative review (Dec 10 2026, 12:35pm ET)

Reviewer did not build the kit. Judged cold against Tiffany's 11:52am brief (Oh My Mahjong reposts it; 52 Pantone colors + natural dovetailed wood backs = matches everything; OMM mats lead in her order; show the jokes, the chest is the punchline of "baggage"; the tiles are the hero; plug Find Your Mat-ch; Glamorous) and her standing rules. Then rebuilt what was basic. Nothing is posted or scheduled. Her copy is untouched, word for word.

Review page (republished 12:31pm, version 1796923888-aba4): https://claude.ai/artifact/VgpzmV33BfyPFPxaNYsvdF . Her round data was not touched (db v577, done = true, no social taps yet).

## Verdict on v1
On-brief in content, basic in execution. Three real problems:
1. **The reel was a slide show.** Every scene was a small picture in the middle of a cream frame with empty bands above and below (the exact thing her safe-zone rule says not to do), still images with a slow zoom, and the 21 match cards flashed by raw on a blank background. Oh My Mahjong would not repost it.
2. **Every tile image was soft.** The faces|backs split was built from a 1,946px copy of OMM's photo and saved 700px tall, then enlarged on the cover, the reel cover, Her colors, Her faces, the tile circles and the Top 12. OMM's 3,948px original was already in the repo.
3. **The angle was said once and never shown.** "Matches everything" was one text line in the reel; the dovetail joint (the prettiest detail of these tiles) appeared nowhere in the carousel; only 4 of her 21 OMM mats were in the carousel.
Smaller: Her faces had its colour chips running into the X button; the 52-shades slide left a third of the card empty.

## What changed (before -> after)
Before/after sheets: assets/social/year-of-the-goat-launch/review/ (reel-before-after.jpg, tiles-before-after.jpg, carousel-before-after.jpg, new-slides.jpg).

| Asset | Before | After | Why |
|---|---|---|---|
| Tile split + circle | 1068x700, soft | 2828x1854 from OMM's 3,948px original, same composition (assets/tiles/goat-dec09/build_split_hires.py -> ...split-5x5@2x.jpg, ...circle@2x.jpg) | 2.6x the detail per tile; the art on the faces is the selling point |
| Album cover + reel cover | upscaled split behind the panel | same cover, same layout, sharp (album_cover_omm.py, FRAME=frame3, TALL=1 for the reel; reel_cover_check PASS) | her cover pick kept exactly; only the blur is gone |
| Reel | v1, 35.7s slide show | **v2, 40.5s, rebuilt** (scripts/social/reels/goat_reel_v2.py -> reel/v2/) | see below |
| Carousel | 11 slides | **13 slides** | two new slides carry the angle and all 21 OMM mats |
| 1b All 52 shades | small photo, empty card | faces fill the card, 6 across x 5 down, sharp | the joke is the colours: show them big |
| 3 Her faces | soft split with white bars, chips under the X button | sharp split at its own shape, six chips on one row, clear of the buttons | misformatted look fixed |
| NEW 3b Why she matches everything | none | the dovetail joint close up; "52 Pantone colors on natural dovetailed wood backs." | her angle, in her brief's words, shown with OMM's best photo |
| 6 / 6b / 6c mats + tile circle | small soft circle | larger sharp circle | the tiles read against each mat |
| NEW 6b2 All 21 of her Oh My Mahjong matches | none | 21 OMM mats in HER order around the tiles, numbered | her brief: feature all the OMM mats; OMM sees its whole line |
| 7 MAT-ched | soft cover in the fan | sharp cover | |
| Story frames | 11 | 13, same changes | |
| Middle post Top 12 | soft tiles in the centre | sharp tiles | |
| FB group post photos | 4 | 5 (adds the all-21 slide) | OMM leads |

### The reel, v2
Built frame by frame (a page animated in the browser, piped to ffmpeg) from OMM's own 4,000px photos. Colour blocks come from the tiles (plum, oak, sage, lilac, pink); each block's lower edge is scalloped like the tiles' dovetail joint. Words on screen are her caption, word for word, plus "Natural dovetailed wood backs" / "These tiles seem to match everything." from her brief.
1. 0.0s Hook: the goat jokers and the dovetail edge, macro, slow pull back. "Meet the exclusive / Year of the Goat / Mahjong Tiles by Oh My Mahjong".
2. 2.4s "52 Pantone colors, exquisite floral details..." over a pan across the real faces.
3. 5.2s "Natural dovetailed wood backs. These tiles seem to match everything." on the joint close up.
4. 8.1s "...and a lavender lacquered chest." The chest rises in on sage green.
5. 10.2s "Some dates bring flowers. This one brings an entire heirloom." The four drawers, one after another.
6. 12.4s "Relationship status? It's complicated. I came with my own mat. 😂" Her mat fills the frame; five of her face picks drop onto it.
7. 15.4s "But we're not letting a little commitment stop us from exploring other mahjong mat and rack combinations." Three match cards rise.
8. 18.0s **All 21 Oh My Mahjong match cards in her order**, dealt onto a stack (breathing room, never edge to edge), named and counted "n of 21", with the real tiles (faces over wood backs) held under them the whole time and the background taking a tint from each mat: "matches everything" shown, not said.
9. 29.9s "Comment MATCH and we'll send you TWO links": the album, and Find Your Mat-ch; "Save 10% at Oh My Mahjong with code MAHJMATCH!"
10. 33.5s The approved animated end card, untouched (set_endcard.py: same motion, speed, rows, 7s hold; OMM's logo is in the rows).
Safe zones: no text above y=260 or below y=1580; pictures and colour run to the edges instead. Silent; she adds Glamorous. Cover: reel/v2/cover.jpg.

## Not changed on purpose
- Her words (profile, caption, rack note): untouched. ig-caption.txt, group-post.txt and the email draft were not edited.
- The dating-profile card frame, slide 1, slides 4 and 5, the end card, the album page block, Find Your Mat-ch (the rebuild owns 1.25.18).
- The 700px split files: match cards and Find Your Mat-ch still read them.

## Still weak / could not fix here
1. **No real Find Your Mat-ch swipes of the Goat** in the reel or carousel: the set is not in the live app until 1.25.18. The plug is a designed frame. When 1.25.18 is live, an app moment can replace scene 9's right-hand card.
2. **The match cards themselves still carry the 700px tile inset** (assets/tiles/goat-dec09/...card-tiles.jpg). At reel and carousel size it reads fine; a card rebuild with the @2x tiles would sharpen all 64 cards and the album page, and is a separate job (cards are published).
3. **Song sync is not locked**: cuts sit on a ~0.5s pulse, which suits Glamorous, but she lays the song in herself, so beats may drift by a few frames.
4. **"Oak" on Her colors / Her faces** is the colour name from the approved colour card. OMM's page says the tiles are birchwood and acrylic with a dovetail joint. The new slides say "wood", not oak. If she wants the chip renamed, it is one line in config/colorcards.json.
5. **Tagging**: her caption does not contain @ohmymahjong and was not edited. The tag goes on in Planoly (Tag people + collaborator invite to @ohmymahjong) and as an @ohmymahjong mention sticker on the story frames when posted.
6. Email preview (site/email/shots) was not re-shot; it shows the cover at small size, where the old softness does not show. The live send pulls the new cover.
7. The review page still warns about one outside stylesheet (it was there before this pass).
8. HQ: this pass did not write to HQ. Main should refresh the HQ Albums/Social line to say the launch section was updated at 12:31pm.

## Rebuild commands
python3 assets/tiles/goat-dec09/build_split_hires.py
python3 scripts/social/tileprofile/goat_kit_assets.py
python3 scripts/social/tileprofile/intro_framed.py year-of-the-goat ; STORY=1 python3 scripts/social/tileprofile/intro_framed.py year-of-the-goat
python3 scripts/social/middle/top12_grid.py year-of-the-goat "assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5@2x.jpg" assets/social/year-of-the-goat-launch/middle/top12.jpg --story assets/social/year-of-the-goat-launch/middle/top12-story.jpg
python3 scripts/social/reels/goat_reel_v2.py        (about 3 minutes; --stills 1.2,6.5,20 for a quick look)
