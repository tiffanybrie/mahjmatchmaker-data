# Year of the Goat (Oh My Mahjong): launch kit, ROUND 3 (Dec 10 2026, night)

Round 3 rebuilds the carousel, its story version, the middle post + its story, the reel (v4) and the launch-day pieces from Tiffany's voice notes of Dec 10 10:40pm, 10:41pm, 10:45pm, 10:52pm, 10:55pm and 10:59pm: docs/social/year-of-the-goat-feedback-dec10.md (every "ROUND 3" section). Every point is in the "Round 3" table below; the Round 2 table is kept under it as history. For posting **Fri Dec 11** after her OK on the review page: https://claude.ai/artifact/VgpzmV33BfyPFPxaNYsvdF (top section "Social drafts"; version in the Round 3 record at the bottom). Nothing is posted, scheduled, or changed on the live site or the Instagram profile.

## Scope decisions (Tiffany, Dec 10 3:45-3:51pm)
- **NO Facebook group post and NO subscriber email for this set** ($2,500 set; she expects nasty comments). Both are off the review page and HQ Social; assets/social/year-of-the-goat-launch/group-post*.txt are deleted. The email entry new-album-year-of-the-goat in site/email (build.py, emails.json, templates/) is NOT to be sent.
- **For future albums: the album email must use the APPROVED album-launch template with our brand fonts** (docs/EMAIL.md "ALBUM LAUNCH EMAIL = APPROVED TEMPLATE", Tiffany Nov 12 3:58pm; source site/email/page/album-launch-email.html, page https://claude.ai/artifact/6vTx8YprmPvDd52YhyGorJ; headlines are Caprasimo IMAGES, body Book Serif). The Goat draft (site/email/templates/new-album-year-of-the-goat.html) set its headline in live Georgia text, which is the wrong font; do not copy it.
- **Launch-day pieces that "always get forgotten" are part of the kit** (section 5): the /links latest-album card (her "link in bio") and the homepage hero with the new album. **The Instagram bio NEVER changes** (Tiffany Dec 10 10:59pm): no bio step, no set name or "Comment MATCH" in the bio.
- **Comment MATCH links for this post are DIRECT**: Find Your Mat-ch https://www.mahjmatchmaker.com/find-your-match?set=year-of-the-goat (live now, 1.25.18) and the album https://www.mahjmatchmaker.com/year-of-the-goat-mahjong-tile-matches (live at launch). It is a post-specific auto-DM on the HQ Social posting checklist; the automation is NOT created yet.

## Oh My Mahjong's own product language (their product page, read Dec 10; facts used on the cards come only from here)
birchwood and acrylic tiles joined with a **dovetail joint**; a palette of **52 Pantone colors**; 168 tiles, 1.4 x 1 x 0.75 in. Chest: soft **lavender lacquer** with a high-gloss shine, a hinged lid on **gold-tone hinges**, the top compartment lined in **rose suede-like fabric**, **four pull-out drawers** with printed lattice borders (jade, blossom pink, plum, cobalt) and fitted lined trays, **fluted clear acrylic handles with champagne gold-tone end caps**, the Oh My Mahjong emblem on one side and a **Goat cameo** on the other; a **12-sided die in a flower-shaped holder**. Dots = clusters of **five-petal blossoms** in plum, rose, sapphire and jade; bams = slender bamboo groves with a **peacock in full display**; craks = brushed numerals on misty blue mountains; winds wrapped in sweeping feathers; flowers = peony, orchid, plum blossom and more; dragons include a **soap framed in blue-and-white porcelain**; jokers = the Goat crowned with blossoms. Racks: Oh My Mahjong Pink Quartz Rack and Pusher Set (their store has no "Pink Swirl"; Pink Quartz is the pink swirled one), My Fair Mahjong Macaron Purple, Miss Mahjong Cornflower Blue Scalloped Acrylic Racks (20 in, per their page). Credit line everywhere: "Photo credit Oh My Mahjong".

## Counts (checked against assets/cards/year-of-the-goat/manifest.json)
64 cards = 21 in her Oh My Mahjong batch (13 current + 8 retired; includes LoveShackFancy Fleur, which she ordered inside that batch) + 38 from 15 other brands + 5 holiday. The old end card said 64 because the holiday 5 were counted. Graphics now say **59 match cards (+5 for the holidays)** and **20+** for Oh My Mahjong (never a fixed 21).

## 1. Dating-profile carousel (13 slides, 1080x1350): assets/social/year-of-the-goat-launch/intro-framed/
Builder: `python3 scripts/social/goat_r2/assets.py && python3 scripts/social/goat_r2/slides.py` (pictures cut into assets/social/year-of-the-goat-launch/r2/).
01 profile (the COVER, no bars) · 02 why-she-matches-everything (bar 1) · 03 52-shades (2) · 04 her-baggage (3) · 05 her-colors (4) · 06 her-faces (5) · 07 her-best-features (6) · 08 racks (7) · 09 her-soulmate (8) · 10 play-the-field-omm (9) · 11 play-the-field-more = "And our favorite non-OMM matches across brands" (10) · 12 and-more = "+32 more matches" (11) · 13 shes-been-matched (plain end card).
Caption: assets/social/year-of-the-goat-launch/ig-caption.txt (hers, plus "@ohmymahjong" on its own line above the hashtags).

## 2. Story version (13 frames, 1080x1920): assets/social/year-of-the-goat-launch/intro-story/frames/story-NN-*.jpg
The same cards at 1.2x (card 984px wide, y 84 to 1836). Round 3: words start at y ~175 (FYM-REEL-RULES rule 30, was 250) and each card is composed from the top down.

## 3. Middle post + its story, TWO colourways for her to pick: assets/social/year-of-the-goat-launch/middle/
No plum or dark ground anywhere. A = LILAC (soft lilac ground, peach accents). B = NEUTRAL (warm cream, peach + green accents).
omm-current-and-retired-lilac.jpg / -neutral.jpg (1080x1350): same layout as round 2; the "Save 10% ... MAHJMATCH" line is OFF the image and in middle/caption.txt (a plain caption drafted by Claude: needs her OK); "Comment MATCH to see every match card" stays; standard lockup with tagline.
omm-mats-story-lilac.mp4 / -neutral.mp4 (8s loops) + .jpg stills: layout and motion exactly as round 2, recoloured. Builder scripts/social/goat_r2/middle_story.py [lilac|neutral].

## 4. Reel v4: assets/social/year-of-the-goat-launch/reel/v4/
year-of-the-goat-reel.mp4 (1080x1920, 30fps, silent: she adds **Glamorous, Fergie ft. Ludacris**), cover.jpg (= the opening frame), timeline.json, post-text.txt. Builder scripts/social/goat_r2/reel_v4.py. reel/v3 (v3 + the B and C clips) stays as the record of what she reviewed.
Scenes: opening frame 0-2.6 · faces 2.6-6.6 · backs 6.6-10.4 · chest 10.4-15.0 · heirloom 15.0-18.2 (untouched; peach behind) · her own mat 18.2-22.8 · ...but I play the field 22.8-27.4 · match cards = VERSION B wall 27.4-36.4 · CTA (album gallery + Find Your Mat-ch phone) 36.4-44.0 · approved end card 44.0-51.0 (reel/v2/endcard.mp4, untouched).
Real Find Your Mat-ch, re-captured for round 3 (scripts/social/goat_r2/fym_capture_r3.py, live app 1.25.19, r2/fym3/): only mats IN her album, racks that CONTRAST with the mat: Year of the Goat + My Fair Macaron Purple (her own lilac pick, kept), Anastasia + Miss Mahjong Cornflower Blue Scalloped, Flor de Oro + My Fair Macaron Pink, Chantilly + My Fair Macaron Purple, Jade + Peace Love Mahjong Pink. Heron is never shown. (Oh My Mahjong Pink Quartz cannot be picked in the app for this set: "too short for these tiles".)

## 5. Launch-day site updates (shown on the review page; NOT live)
- **The Instagram bio never changes** (her rule, Dec 10 10:59pm). "Link in bio" = the /links page. The only per-launch pieces are the /links latest-album card and the Comment MATCH auto-DM for this post (direct links, in assets/social/year-of-the-goat-launch/launch-day-profile.txt, which no longer holds any bio text).
- /links latest-album card: assets/links/v2/feature-year-of-the-goat.jpg (896x492) + album-year-of-the-goat.jpg; staged card HTML site/livepatch/links-goat-dec10/card.html (the words "now available" are left off), preview links-card-goat.png. On launch day: NEWSET in scripts/covers/holiday/links_build.py, pin + warm jsDelivr, paste. (The card band is still plum #75465e: flagged below.)
- Homepage hero, Goat version: site/livepatch/home-hero-goat-dec10/hero-goat.html = the hero block as it is live on Dec 10 (rollback copy live-hero-dec10-rollback.html) with only its five asset URLs pointed at assets/albums/fym-band/year-of-the-goat/. Round 3: the phone LEADS with the Year of the Goat mat (poster + a 1.3s first hold), then swipes through Anastasia, Flor de Oro, Chantilly, Jade with contrasting racks; card-a = the app's Goat match card, card-b = the app's Anastasia + Cornflower Blue card (the Chantilly + blue card is gone). Previews home-hero-goat-desktop.png / -phone.png. Replace <COMMIT> with the pinned commit at paste time. Builder scripts/social/goat_r2/site_pieces.py.

## Reel v5 (Dec 10 11:42pm to 11:48pm notes): assets/social/year-of-the-goat-launch/reel/v5/
year-of-the-goat-reel.mp4 (49.4s, silent; Glamorous), cover.jpg (= the STANDARD reel cover, assets/covers/albums/reel-tall/year-of-the-goat.jpg), timeline.json, post-text.txt. Builder scripts/social/goat_r2/reel_v5.py. Its own review page (NEW link, the album review page was NOT republished): https://claude.ai/artifact/LiUngbzf9cbMKsvUQVUieH (version 1796964649-f94a). HQ hq/social v45 points to it.

Colours sampled from Oh My Mahjong's open-chest photo (03-Tile_Yoga_Top.jpg; pixels picked by hue range, median of the lit pixels):
| Swatch | Hex | Where it comes from |
|---|---|---|
| Chest lilac | `#d5c0d3` | lit lacquer (all-lacquer median `#bba6bb`) |
| Lining coral | `#de9d96` | lit lid lining (all-lining median `#bc786f`) |
| Jade tray green | `#72a69e` | the green drawer photo (04); the open-chest photo has no green |
| Light green | `#cdd7b8` | the baggage frame's ground (ours, not sampled) |
| Text aubergine | `#4b2a45` | a deep shade of her plum face colour, for words on light panels |

| Her point | What v5 does |
|---|---|
| Green box | Removed; "...but I like to play the field." on a white plate; mats on white |
| White behind mats / match cards | Mat wall and match cards on white |
| Circles | Removed from the CTA (flat). The baggage frame was left exactly as approved (it still has its soft light-green and peach shapes) |
| Text height | "This one brings an heirloom." starts at y 176 like every other scene; drawers moved up |
| Copy flow | "It's complicated. I came with my own mat..." -> "...but I like to play the field." |
| Match cards: fill the screen | Her top nine Oh My Mahjong match cards, 3 x 3 from the top of the frame, each whole; the moving wall B is gone |
| Album CTA | A photo album page: cover card on top, six match mock-up cards under it, nothing off screen; "Browse 59+ Year of the Goat tiles match mock-up cards" |
| OMM racks in the phone | NOT DONE: the live app (1.25.19) marks every Oh My Mahjong rack "Too short for these tiles" for this set and will not place it, so no real screen can show Pink Quartz or Hot Pink. Needs the rebuild lane (rack-fit rule in builder/table_view/preview_tv.js `fits`) or her ruling. The v4 screens stay |
| Reel cover | Standard reel cover: no "Meet the", no "Mahjong Tiles"; logo 112px, the grid standard (Sadie Jane and Juniper; Main Dec 10 11:55pm). The 4:5 album cover keeps 150px. The reel's opening frame is unchanged |
| Chest-photo colours | Lilac panel + aubergine words on "all 52 shades of me" and "This one brings an heirloom"; coral behind the drawers and as the accent line. Not applied to the carousel/story (approved, and the album review page is frozen while she reviews) |
| Hero wording | Staged hero says "or browse our Match Albums" (site_pieces.py); the rollback file still holds the live wording ("my") so it stays a true rollback copy. Not pasted live |

## Reel v6 (Tiffany ROUND 5, Dec 11 12:49am): assets/social/year-of-the-goat-launch/reel/v6/
year-of-the-goat-reel.mp4 (50.5s, ~10 Mbps, encode_hq.py), story-link-preview.png, cover.jpg, timeline.json. Builder scripts/social/goat_r2/reel_v6.py. v5.x folders are superseded.
Review page (NEW link): https://claude.ai/artifact/WUzb1Th2EvPU4emXJZqdvz (1796969019-fb5e); HQ hq/social v48. layout_lint: no text or link-bar failures; FOCAL LOW on the faces scene (approved) and on the baggage frame (64-66%: the chest was moved DOWN at her request, so this one is her call over the lint).
Scenes: opening 0-2.6 · faces 2.6-6.6 · backs 6.6-10.4 · baggage frame 10.4-17.4 (chest 3s, then the four drawer cut-outs, 0.9s each) · It's complicated 17.4-22.0 · play the field 22.0-26.6 · match cards 26.6-35.1 · CTA 35.1-43.5 · approved end card 43.5-50.5.
| Her point | What v6 does |
|---|---|
| Chest too high, too close to the words | Chest box 850 x 1002 at y 600-1602 (was 800 wide at y 500-1443) |
| Drop the heirloom scene; blink through the chest photos as cut-outs | Scene removed. The baggage frame keeps its words and the picture changes, stop-motion, through the four drawer photos (transparent cut-outs; no slide, no fade) |
| Stickers look cheesy | "super versatile" and "soulmates" are white pill labels in navy Playfair italic, no tilt, no handwriting |
| ONE thin link bar; everything else down and bigger | LINK BAR x 240-840, y 1620-1740 (layout_lint ZONE updated). Chest, match cards and the CTA now run down to ~y 1500-1600 |
| Match cards: too much text and flashing, too fast | Her top FOUR Oh My Mahjong cards, 2 x 2 at 452 x 565 (were nine at 276 x 345), one heading, one soft arrival, held 8.5s |
| Album CTA: same size as the FYM card area; page turn, then arrow where only the mat changes | Album card 440 x 550 beside the phone (its mat card is ~437 wide): the cover turns open about its spine, then a navy arrow advances through five match mock-up cards; "Browse 59+ Year of the Goat tiles match mock-up cards" |
| FYM frame: phone touching, stray "Create your own", space | Phone 466 x 961 with clear air on every side (the album's arrow sits inside the card), "create your own" removed, phone runs to y ~1591 |
| OMM racks | NOT YET: waiting for Main's word that the app allows them; swipes unchanged |
| End card | Untouched (her call pending); its logo rows still pass through the link bar |
Still as approved: opening frame, faces, backs, It's complicated (mat edge passes behind the link bar), the mat wall.

## Reel v5.2 = ONE reel that also works as a story (Tiffany Dec 11 12:39am; replaces the separate story cut)
Files: assets/social/year-of-the-goat-launch/reel/v5.2/ = year-of-the-goat-reel.mp4 (49.4s, 10.9 Mbps, encode_hq.py CRF 8), story-link-preview.png (a reel frame with a mock link sticker), cover.jpg, timeline.json, .lines.json. reel-for-story.mp4 is DELETED (no separate story version, ever).
- Review page (NEW link): https://claude.ai/artifact/5qqJLN11fwiR8VjPFaYg5o (1796968126-a9fb); HQ hq/social v47.
- LINK ZONE x 240-840, y 1540-1700 is free of our text and key imagery in every frame of our scenes. The only change from v5.1: the four drawers in the heirloom scene are scaled to 90% from their top edge (the lower pair ran to y 1620; they now end at y ~1514). No band, no box, no cue.
- Passing THROUGH the zone, left as they are (her call if either should move): (1) "It's complicated": the lower border of the Goat mat photo (the mat fills the frame; the tiles row ends at y ~1434). (2) The APPROVED end card: its moving rows of partner logos run through the zone for the last 7 seconds. Clearing it means scaling the end card to about 80%, which changes an approved piece, so it was not done.
- layout_lint.py: LINK ZONE check added for reels; with a .lines.json sidecar the text checks use OUR text boxes, so words printed on products (JOKER, DRAGON, match cards, app screens) are ignored; without a sidecar it uses OCR minus a product-word list. v5.2 result: no text or link-zone failures; one remaining FAIL in an approved scene (faces: content centre at 62-63% of the height).

## Reel v5.1 + story cut + layout lint (Dec 10 11:53pm and Dec 11 12:01am rules)
Files: assets/social/year-of-the-goat-launch/reel/v5.1/ = year-of-the-goat-reel.mp4 (49.4s, 10.9 Mbps), reel-for-story.mp4 (8.7 Mbps), story-link-preview.png, cover.jpg (112px logo), timeline.json, *.lines.json (text line boxes). Builder: scripts/social/goat_r2/reel_v5.py [--story]. v5 (reel/v5/) is the soft 3.1 Mbps render and is superseded.
- **Review page (NEW link, not the album review page):** https://claude.ai/artifact/8eqkSWiNVydcUDHBWCpAki (1796967359-1fa5). An artifact file may be at most 32 MiB, so the two players there are 4.6 Mbps previews and the page links to the full-quality files (raw GitHub at commit 6d5480d8). HQ hq/social v46.
- **Encode** (scripts/social/reels/encode_hq.py, shared): PNG screenshots -> raw RGB pipe -> ONE libx264 High encode, preset slow, maxrate 20M, end card decoded into the same encode. CRF: the rule says 15, but CRF 15 gave 5.8 Mbps on this reel (long held scenes) and failed the 8 Mbps gate; the reel is CRF 8 and the story CRF 9 (lower CRF = higher quality). The two rule numbers conflict for calm reels: Main to settle (keep the gate, or keep CRF 15).
- **Story cut**: a cream band covers y 1480-1920; the LINK ZONE x 240-840, y 1500-1640 is empty for the whole video; a small "tap for the match album" cue sits under it (y ~1660). Drawers, the match-card grid and the album + phone are scaled up above the band; full-bleed photos end at the band; the approved end card is fitted whole above it (832px wide, sides filled with its own ground).
- **Middle story (4 solid grounds)** re-rendered through the same encoder (21.9 Mbps each); the bottom row's RETIRED tags moved to the top of their mats (they sat in the bottom 10%).
- **Beaumont sharp copy**: assets/social/beaumont-launch/reel/v1/beaumont-fym-reel-hq.mp4 (scripts/social/reels/beaumont_reencode_hq.py), from the reel's own lossless PNG stills + its end card clip. Why v1 was soft: every still was its own `-preset veryfast -crf 18` clip, and the end card was a third-generation encode (Deco end card mp4 -> PNG -> veryfast CRF 18), 2.2 Mbps overall. The HQ copy is 3.8 Mbps: a reel of held stills cannot reach 8 Mbps at any quality, so its gate is the 100% frame check, not the bitrate. Its end card is still decoded from the existing clip (no lossless source of that animation exists here).
- **textfit.py / layout_lint.py** (scripts/social/): the shared text helper runs in the builders (middle_story.py repairs; slides.py --audit and reel_v5.py report line boxes into .lines.json sidecars); the lint is a required step in docs/rebuild/ALBUM-STEPS.md B.
- **Lint results, Dec 11:**
  - PASS: all 13 carousel cards and the middle post (image checks), reel-for-story.mp4, the four middle story videos.
  - reel v5.1: the changed scenes pass after two fixes (match-card grid narrowed to stay left of the button strip and its heading moved to y 204; album + phone pulled left of the strip). Remaining FAILS are all in APPROVED scenes and were not changed: "JOKER" printed on the tiles in the bottom 10% (opening frame, faces scene), the faces scene's content centre at 62-63% of the height, "DRAGON" printed on the Goat mat at y ~1790 ("It's complicated").
  - APPROVED carousel, listed not changed: orphans "Why she matches / everything" (card 02), "A 12-sided die in a flower-shaped / holder" (card 04 caption), "OH MY MAHJONG / MATCHES" (20+ tile, card 10); "She's been / MAT-ched!" is a forced two-line headline (card 13).
  - APPROVED story frames, listed not changed: the kicker line sits at y 190 (2px inside the top 10%) on frames 2-12, and the "DATING PROFILE" sign-off sits at y 1758 (inside the bottom 10%) on frames 1-12; same orphans as the carousel.

## Round 4: her point -> what changed (Dec 10 11:34pm; everything else in the carousel + story is APPROVED and was not touched)
| Her point | What changed |
|---|---|
| Her soulmate: the mat is never named | Under the photo: "Find Your Mat-ch table view: Year of the Goat tiles on the Year of the Goat mat", then "Official pair", then the Comment MATCH line |
| +32 more card: too much white space; 5 columns, another row; one count line, no 38 | 5 columns x 7 rows, mats 126px (were 116px), all 32 mats + a 3-wide Comment MATCH block, so "+32 more matches" is exactly what is shown; line "from 15 more brands, each on its own match card" |
| Last card: match cards too small; 3 big ones; too much text; text lower | Three cards 312px wide (Anastasia, the Goat mat, Flor de Oro; were five at 200px); text cut to "Comment MATCH for TWO links: her album of 59 match cards and Find Your Mat-ch." + the code line; phone smaller; "try her on any mat" dropped |
| Story version: all good, same fixes | Frames 9, 12, 13 rebuilt; the other ten are unchanged |
| Middle post: neutral, NO green; keep our logo; no carousel | middle/omm-current-and-retired-neutral.jpg: off-white + peach only. The lilac version is deleted |
| Middle story: remove the circles; solid options | Four solid grounds, same layout and motion: omm-mats-story-peach / -beige (#f6e9e0, the Sadie Jane middle post) / -lilac / -white (.mp4 + .jpg) |
| Standing: neutrals (white, off-white/beige, peach) are the default so the mats pop | Noted here for the next kit; rule text is Main's to add |

Round 4 record: review page **1796963937-6de5** (over 1796963017-03ae; her doc done = true), HQ hq/social v44. Sections 1-3 above describe round 3; where they differ, this table is current (card 12 layout, end card, middle post = one neutral image, story = four solid grounds).

## Round 3: her point -> what changed
| Her point (Dec 10, 10:40pm to 10:59pm) | What changed |
|---|---|
| Order is wrong: the profile card is the cover | 01 = profile card (no dashes); then Why she matches everything (dash 1) ... +32 more matches (dash 11). Files renumbered |
| "swipe to / meet her" set in two alignments | One line, one alignment: "swipe to meet her" with the arrow |
| "My type" card: yes | Not touched (only its dash moved to slot 2) |
| Baggage: don't break "lacquered" onto its own line; no forced breaks | No forced breaks anywhere in her lines; the line wraps naturally on the cover and on Her baggage. It now reads "A lavender and gold lacquered chest, to be precise." as she said it in the note (her written line had no "and gold": one word to revert, BAGGAGE in slides.py) |
| Goat cameo not centred | Centred in its circle |
| Her colors: bring back the arrows | Three callout arrows (line + ringed dot): White acrylic, Dovetail joint, Birchwood back. Nothing else on the card changed |
| "crowned with blossoms" -> "crowned with flowers" | Done |
| Racks: remove "her wall" (a 14-tile hand, not a wall); rack pictures larger | Wall removed; the three rack photos are 420x250 (were 300x176) and fill the card |
| Soulmate: text up, centred between mat and buttons; add the Comment MATCH line | "Official pair: her tiles on her own mat" moved up; under it "Comment MATCH for a link to our free mockup tool, Find Your Mat-ch" (italic Your) |
| "But she likes to play the field": no stacked breaks; stronger subline | One line (type sized to the line); subline in navy semibold: "Our favorite Oh My Mahjong matches, current and retired." |
| Replace "And with other brands too" | "And our favorite non-OMM matches across brands" (Britt Mills x3, Bespoke, Betty June & Jeannette, Miss Mahjong); next card "+32 more matches": "38 matches from 15 more brands, each on its own match card." + Comment MATCH for the whole album. Counts checked against the manifest: 64 = 21 + 38 (15 brands) + 5 holiday; 38 - 6 = 32 |
| Last card: logo on the left without tagline; pill and "try her on any mat" not parallel; fan hides the cards | Standard lockup (wordmark + "Matching mahjong tiles, mats & racks" ribbon), centred; the label and the handwritten line share one angle; five match cards in a row so each one shows |
| Story version: same edits; text can sit higher | Same edits on all 13 frames; words start at y ~175 |
| Middle post: plum "makes all the mats look awful"; take the code off the image | Two light colourways (lilac + peach; cream + peach/green); code line moved to middle/caption.txt; Comment MATCH stays |
| Middle story: "definitely not bad", only the dark colour | Same layout and motion, the same two colourways |
| Peach + green make the purples pop; no lilac-on-lilac, grey or plum grounds | Carousel "20+" tile is green (was plum); middle post + story accents; reel grounds (below) |
| Colour card: back = birchwood + white | GOLDENROD "wood glow" chip removed (config/colorcards.json, config/profiles/year-of-the-goat.json); colour card rebuilt |
| Reel pacing: "give people a minute" | Chest 4.6s (was 3.0), It's complicated 4.6s (3.2), play the field 4.6s (3.4), match cards 9s and slower, backs 3.8s, CTA 7.6s |
| Reel chest frame cut off / under the bottom band | Words from y 176, chest directly under them, ending above y 1480; same green, a peach accent |
| Reel colour: lilac is the set colour, not plum | Opening panel and faces band lilac; peach behind the drawers, the mat wall and the match cards; green plate on the wall |
| "This one brings an heirloom": keep | Copy, layout and motion untouched; only the ground behind the drawers went from lilac to peach (her 10:55pm note) |
| Match cards: VERSION B | B is in the reel (same look, slightly slower, on peach). A and C are out |
| Find Your Mat-ch phone landed on Heron (not in the album) | Phone re-captured from the live app: Goat, Anastasia, Flor de Oro, Chantilly, Jade only; the builder refuses any mat that is not in the album |
| Racks must contrast with the mat | Re-captured with contrasting racks (section 4). The Goat mat keeps her lilac racks |
| Album visual: a gallery, not a fake book | Five different match cards fan out behind the album cover; labels "browse her ready-made matches" / "create your own" |
| Album cover on that frame: logo small, "tiles" orphaned | Standard cover layout drawn for the reel with a large Oh My Mahjong logo and "Year of the / Goat Tiles" |
| Reel/story safe zone: bring everything up | Words start at y ~176 on every reel scene; bands shortened so pictures sit higher |
| End card | reel/v2/endcard.mp4 concatenated unchanged |
| Homepage hero: Goat mat front and centre, not Chantilly | Phone leads with the Goat mat; second card = Anastasia + Cornflower Blue (section 5) |
| Bio never changes | Bio text removed from the kit, the review page and HQ; /links card + per-post auto-DM kept |

## Round 2: her point -> what changed (history; superseded where Round 3 differs)
| Her point (Dec 10) | What changed |
|---|---|
| INTERESTS: Woodworking, not Fine china | Profile card pills: Peacocks · Woodworking · Botanical gardens · Family heirlooms (copy doc + profile config updated) |
| Never "from Oh My Mahjong's own photo" | Every credit reads "Photo credit Oh My Mahjong" |
| Use Oh My Mahjong's own product language | Read their product page; birchwood, dovetail joint, five-petal blossoms, the soap framed in blue-and-white porcelain, etc. (section above). No "oak", no "wood backs" |
| Never "9 dot"; just "Dots" | Best features label = "The dots"; no numbered tile names anywhere |
| Profile card text in 2 columns with white space | Profile card rebuilt: each prompt runs the full width of its box |
| Progress bars: each card in its own slot | 10 slots: 52 shades = 1, Her baggage = 2, Her colors = 3 ... and 32 more = 10 |
| MY TYPE / MOST LIKELY TO as heart labels above the line | Heart labels above her lines on 52 shades, Her baggage and Her soulmate (RELATIONSHIP STATUS) |
| Chest: say more; lavender AND gold; what's inside | Her baggage: open chest + three detail photos (four drawers with fitted lined trays, the 12-sided die in its flower-shaped holder, the Goat cameo) + three fact lines in OMM's words (high-gloss lavender lacquer, gold-tone hinges and rose suede-like lining, fluted clear handles with champagne gold-tone caps) |
| Her colors: side view; no layer colours; not "white face" | Side-view photo with White acrylic / Dovetail joint / Birchwood back; chips BIRCHWOOD + WHITE; supporting colours from her faces. The colour-wheel block is gone from this card |
| Back chip OAK -> BIRCHWOOD | config/colorcards.json (kept #bc7e4d), colour card rebuilt (assets/colorcards/year-of-the-goat/). GOLDENROD "wood glow" chip is still on the colour card: her note says the back is birchwood + white, so it is flagged for her, not removed |
| Her faces: full faces, more faces, dragons; one column of birchwood at most | 5 x 5 faces (dots, bams with the peacock, craks, flowers, green + red dragon, soap, wind, Goat) + one birchwood column; suit lines in OMM's words |
| "Why she matches everything" FIRST, better image, don't repeat the claim | Slide 1, with the faces|backs photo (used on no other slide) + Oh My Mahjong's logo; the line is said once here ("go with nearly any mat ... always something to coordinate with") and not repeated on later cards |
| Then 52 shades (close-up), then the profile card | Order 01, 02, 03 |
| Best features: goat, peacock, flowers, dragons, dots, OMM's descriptions | Five groups with OMM's words under each |
| Racks: Cornflower looks warped; real racks from brand sites; 3 racks incl. an 18.5in OMM | Three product photos from the brands' own stores, shown as photos (never stretched): OMM Pink Quartz 18.5-inch, My Fair Macaron Purple 20-inch, Miss Mahjong Cornflower Blue Scalloped 20-inch |
| The wall is a single line of tiles | "Her wall: 14 tiles, one row" = OMM's photo of one row of 14 tiles, levelled |
| Rack disclaimer wording | Her sentence word for word |
| "picked for her tiles" + "now who she's dating" on ONE line, lower | One line at the bottom of the card ("all three picked for her tiles ♥ now, who she's dating →") |
| Her soulmate: land the punchline | RELATIONSHIP STATUS ♥ label + "It's complicated. I came with my own mat. 💅" over the real Find Your Mat-ch Table view; "Official pair" under it |
| OMM mats as FULL mats (Flor de Oro was a corner) | All mats cut as full mats (the album's zoom boxes are not used) |
| "Our favorite Oh My Mahjong matches, current and retired"; not fixed 21: "20+" | Slide 10 sub line + a "20+ Oh My Mahjong matches" tile; retired mats tagged RETIRED |
| Comment MATCH bigger; fix the gap under the logo and text in shadow | Big pink Comment MATCH pill on slides 10, 11, 12, 13; nothing sits under the mats |
| One real match card + the other mats; could be the middle post | Middle post: the real Find Your Mat-ch Table view as the big square + 20 mats |
| Other brands card, then "and N more" with a grid | Slide 11 (her top 6 from other brands, full mats) + slide 12 "...and 32 more" (grid of 32 + Comment MATCH block) |
| End card: 5 match cards, the count, an evident Find Your Mat-ch | Five match cards fanned (her #1-5) + a phone on an angle running the real app, labelled Find Your Mat-ch; "59 match cards (+5 for the holidays)"; "TWO links" |
| Story: way too small | Cards 1.2x, edge to edge (section 2) |
| Middle post: full mats, no album numbers, new title, colourful, full frame | Section 3 |
| A STORY filling the frame with all the OMM mats | omm-mats-story.mp4 + still |
| Reel cover: title orphan, logo larger, keep our purple | Opening frame: "Meet the / Year of the Goat (one line) / Mahjong Tiles", Oh My Mahjong logo 232px tall, our purple panel + frame + wordmark |
| Reel faces: kill the scallop, move everything up, stay longer | Straight edge, words start at y 262 with 100px of air under them, 4.0s |
| Reel backs: new photo, frame on the tile down to the dovetail back, use "versatile" | Side-view photo (not used elsewhere in the reel), camera settles on the tile and its birchwood back, "super versatile" sticker lands on the back, "These tiles seem to match everything." |
| Reel chest: white handles, move up, new copy | Handles see-through on the green; MOST LIKELY TO ♥ "Show up with baggage: a gorgeous lavender and gold lacquered chest" |
| Reel heirloom frame: animation too distracting | Four drawers settle into a 2 x 2 one after another and hold for 1.5s; "This one brings an heirloom." |
| Commit to the dating thread, land each punchline | MY TYPE, MOST LIKELY TO, RELATIONSHIP STATUS labels lead the three jokes; then "...but I play the field." |
| "I came with my own mat": no emoji, smaller, more mat, soulmates sticker | Done; the whole mat is in frame |
| Worst frame ("not letting a little commitment...") | Replaced by "...but I play the field." over a full-frame moving wall of her 20+ current and retired Oh My Mahjong mats |
| Match cards: bigger, breathing room, no tiles strip, "our favorite Oh My Mahjong match cards", three versions | A carousel (in the reel), B wall, C swipe right (clips); 752px cards, heading and name clear of the card, no NEWS/joker strip |
| CTA: album as a book + phone with real Find Your Mat-ch; "Our"; no Mahj Matchmaker; "Comment MATCH. We'll send you 2 links." | Done: album cover with a turned corner and match cards behind it, phone swiping the Goat through OMM mats in the real app |
| End card: keep exactly | reel/v2/endcard.mp4 concatenated unchanged |
| FB group post + email | Removed for this set |
| "@ohmymahjong" in her caption; posting instructions on HQ, not chat | Caption line added; checklist on HQ Social |

## Still open / flagged (round 3)
- "A lavender and gold lacquered chest" on the cover and Her baggage follows her spoken line in the 10:40pm note; her written profile line (docs/social/year-of-the-goat-copy.md) says "A lavender lacquered chest". One constant to revert.
- middle/caption.txt is a plain caption drafted by Claude for the middle post (it carries the code line that came off the image). Needs her OK like any wording.
- ALBUM COVER FILE: FIXED Dec 10 11:40pm (Main's ask). assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg (+ w800, + reel-tall 9:16) rebuilt with the standard builder: `FRAME=frame3.png python3 scripts/covers/album_cover_omm.py assets/tiles/goat-dec09/oh-my-mahjong-year-of-the-goat-split-5x5@2x.jpg scripts/covers/holiday/omm_white.png 150 "Year of the<br>Goat Tiles" "136,114,149" <out>` (TALL=1 for the reel cover; reel_cover_check PASS). Same photo, panel colour and layout as before; only the logo (now 150px) and the title break changed. The staged album block (site/livepatch/year-of-the-goat-album-dec10) has its cover URL repinned to commit fdb2d146 (jsDelivr warmed, 200); its other 72 URLs stay on their old pin. The /links thumbnail is rebuilt from the new cover.
- /links card band: FIXED the same pass: no plum; lilac band (#887295) with a peach "New" pill lettered in green.
- The album's own match cards (assets/cards) and the app's older saved cards (r2/fym/card-chantilly.jpg, card-flor-de-oro.jpg) carry tone-matched racks; they are no longer used in the hero. The Her soulmate picture and the end-card phone show the Goat mat with her lilac racks (her pick).
- Mobile colour card: with two back chips the pair sits left of centre under "THE BACKS" (builder layout for 3 chips).
- OMM PINK QUARTZ ON THE RACKS CARD (checked Dec 10 11:40pm): NOT swapped, because no Oh My Mahjong rack is longer. Every OMM rack is 18.5 in (config/rack-lengths.json: Hot Pink, Agate, Pink Quartz, White Acrylic; Tiffany Nov 6: "all OMM racks are 18.5"). The app's rule (builder/table_view/preview_tv.js `fits`) calls any rack of 18.5 in or less "too short" for a tile wider than 0.95 in, because a 19-tile wall of 1-inch Goat tiles is 19 in. That is exactly what her own Racks-card sentence says (14 fit on an 18.5-inch rack; go 20 or 21 in if you don't want the tiles to extend past the walls), and the 18.5-inch OMM rack on the card was her ask (3:29pm). Open for her: keep the OMM 18.5 pick with her sentence (as built), or drop the OMM rack for a third 20-inch rack. Miss Mahjong 20 in is from their product page; My Fair 20 in is her figure.
- Find Your Mat-ch (rebuild lane): the review page's step 1 still reads the cached live version 1.25.15 (config/fym-live-cache.json); the live page served 1.25.19 during the round-3 capture.
- Comment MATCH auto-DM for this post is NOT created yet. Song sync is not locked (she lays Glamorous in herself).
- LoveShackFancy Fleur is shown among the Oh My Mahjong matches because it sits in her Oh My Mahjong batch (#15).

## Round 3 record
- Review page republished again with the fixed album cover + the lilac /links card: version **1796963017-03ae** (current).
- Review page republished Dec 10 11:18pm ET: version **1796962706-2095** (over 1796939237-280e). Her review doc was v577, done = true, last updated 16:23Z, no social taps: nothing of hers was touched. Old clips s/reelB.mp4, s/reelC.mp4 and the plum story were removed from the page. The review builder now shows two videos side by side under one approval (scripts/albumreview/build_review.py `videos`, review_template.html `.svids`).
- HQ: hq/social v43 (only the Goat item, the Fri Dec 11 plan rows and the plan note changed; both captions are in the Goat item). posts/2026-12-11-year-of-the-goat-launch was not changed (her caption is the same).
- Commits: e3bf6597 (carousel, story, middle post, colour card), 97c3fe7c (reel v4, app re-capture, hero, bio removal), fdb2d146 (album cover + /links card), plus the commit that carries this line (block repin, record).
- Not done here, on purpose: nothing posted or scheduled, Planoly not touched, live site and Instagram not touched.

## Round 1 record (superseded)
docs/social/year-of-the-goat-review.md (12:35pm creative review of v1) describes reel v2 and the 13-slide round-1 carousel; those files were replaced by this round. reel/v2 keeps only the approved end card (endcard.mp4, end.png), its cover and timeline.

## Reel v7 (Dec 11, FYM 1.25.20 live + new brand styling): assets/social/year-of-the-goat-launch/reel/v7/
year-of-the-goat-reel.mp4 (50.5s, 9.98 Mbps, encode_hq.py CRF 8), story-link-preview.png, cover.jpg, timeline.json. Builder scripts/social/goat_r2/reel_v7.py (v6 untouched). Changed: OMM's own racks in the swipes (Anastasia + Oh My Mahjong Pink Quartz, Jade + Oh My Mahjong Hot Pink; both available in the app; r2/fym7 via fym_capture_v7.py at 3x); no flame-pink grounds (the "It's complicated" panel and ground are warm off-white #fdf8f3), navy ink #1f3a6b for text, "Your" #d6608c, navy Pair-pill buttons with a solid rainbow strip (Comment MATCH + the two CTA labels). Unchanged: end card, openers, timings. layout_lint: no text/link-zone failures; FOCAL LOW only in approved faces + chest scenes (same as v6).
