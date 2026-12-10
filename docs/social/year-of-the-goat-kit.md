# Year of the Goat (Oh My Mahjong): launch kit, ROUND 2 (Dec 10 2026, 5pm ET)

Rebuilt end to end from Tiffany's voice feedback of Dec 10 3:29pm (carousel, story, middle post) and 3:44pm (reel): docs/social/year-of-the-goat-feedback-dec10.md. Every point is in the "Round 2" table below. For posting **Fri Dec 11** after her OK on the review page: https://claude.ai/artifact/VgpzmV33BfyPFPxaNYsvdF (top section "Social drafts", republished 4:47pm ET, version 1796939237-280e; her review doc was v577, done = true, no social taps). Nothing is posted, scheduled, or changed on the live site or the Instagram profile.

## Scope decisions (Tiffany, Dec 10 3:45-3:51pm)
- **NO Facebook group post and NO subscriber email for this set** ($2,500 set; she expects nasty comments). Both are off the review page and HQ Social; assets/social/year-of-the-goat-launch/group-post*.txt are deleted. The email entry new-album-year-of-the-goat in site/email (build.py, emails.json, templates/) is NOT to be sent.
- **For future albums: the album email must use the APPROVED album-launch template with our brand fonts** (docs/EMAIL.md "ALBUM LAUNCH EMAIL = APPROVED TEMPLATE", Tiffany Nov 12 3:58pm; source site/email/page/album-launch-email.html, page https://claude.ai/artifact/6vTx8YprmPvDd52YhyGorJ; headlines are Caprasimo IMAGES, body Book Serif). The Goat draft (site/email/templates/new-album-year-of-the-goat.html) set its headline in live Georgia text, which is the wrong font; do not copy it.
- **Launch-day pieces that "always get forgotten" are now part of the kit** (section 5): Instagram bio + link in bio, the /links latest-album card, the homepage hero with the new album.
- **Comment MATCH links for this post are DIRECT**: Find Your Mat-ch https://www.mahjmatchmaker.com/find-your-match?set=year-of-the-goat (live now, 1.25.18) and the album https://www.mahjmatchmaker.com/year-of-the-goat-mahjong-tile-matches (live at launch). It is a post-specific auto-DM on the HQ Social posting checklist; the automation is NOT created yet.

## Oh My Mahjong's own product language (their product page, read Dec 10; facts used on the cards come only from here)
birchwood and acrylic tiles joined with a **dovetail joint**; a palette of **52 Pantone colors**; 168 tiles, 1.4 x 1 x 0.75 in. Chest: soft **lavender lacquer** with a high-gloss shine, a hinged lid on **gold-tone hinges**, the top compartment lined in **rose suede-like fabric**, **four pull-out drawers** with printed lattice borders (jade, blossom pink, plum, cobalt) and fitted lined trays, **fluted clear acrylic handles with champagne gold-tone end caps**, the Oh My Mahjong emblem on one side and a **Goat cameo** on the other; a **12-sided die in a flower-shaped holder**. Dots = clusters of **five-petal blossoms** in plum, rose, sapphire and jade; bams = slender bamboo groves with a **peacock in full display**; craks = brushed numerals on misty blue mountains; winds wrapped in sweeping feathers; flowers = peony, orchid, plum blossom and more; dragons include a **soap framed in blue-and-white porcelain**; jokers = the Goat crowned with blossoms. Racks: Oh My Mahjong Pink Quartz Rack and Pusher Set (their store has no "Pink Swirl"; Pink Quartz is the pink swirled one), My Fair Mahjong Macaron Purple, Miss Mahjong Cornflower Blue Scalloped Acrylic Racks (20 in, per their page). Credit line everywhere: "Photo credit Oh My Mahjong".

## Counts (checked against assets/cards/year-of-the-goat/manifest.json)
64 cards = 21 in her Oh My Mahjong batch (13 current + 8 retired; includes LoveShackFancy Fleur, which she ordered inside that batch) + 38 from 15 other brands + 5 holiday. The old end card said 64 because the holiday 5 were counted. Graphics now say **59 match cards (+5 for the holidays)** and **20+** for Oh My Mahjong (never a fixed 21).

## 1. Dating-profile carousel (13 slides, 1080x1350): assets/social/year-of-the-goat-launch/intro-framed/
Builder: `python3 scripts/social/goat_r2/assets.py && python3 scripts/social/goat_r2/slides.py` (pictures cut into assets/social/year-of-the-goat-launch/r2/).
01 why-she-matches-everything · 02 52-shades (bar 1) · 03 profile · 04 her-baggage (bar 2) · 05 her-colors (bar 3) · 06 her-faces (4) · 07 her-best-features (5) · 08 racks (6) · 09 her-soulmate (7) · 10 play-the-field-omm (8) · 11 play-the-field-more (9) · 12 and-more (10) · 13 shes-been-matched (plain end card).
Caption: assets/social/year-of-the-goat-launch/ig-caption.txt (hers, plus "@ohmymahjong" on its own line above the hashtags).

## 2. Story version (13 frames, 1080x1920): assets/social/year-of-the-goat-launch/intro-story/frames/story-NN-*.jpg
The same cards at 1.2x: the card is 984px wide and runs y 84 to 1836; words stay inside y 250 to 1640. (Round 1 was 0.975x with the card centred in the safe band.)

## 3. Middle post + its story: assets/social/year-of-the-goat-launch/middle/
omm-current-and-retired.jpg (1080x1350): "Year of the Goat" + Oh My Mahjong's logo, "Current and retired Oh My Mahjong matches", 21 full mats (retired tagged), no numbers, the big square = the real Find Your Mat-ch Table view, Comment MATCH.
omm-mats-story.mp4 (8s loop) + omm-mats-story.jpg: four rows of the Oh My Mahjong mats sliding edge to edge, plate "Year of the Goat: versatile birchwood backs + 52 Pantone colors". Builder scripts/social/goat_r2/middle_story.py.

## 4. Reel v3: assets/social/year-of-the-goat-launch/reel/v3/
year-of-the-goat-reel.mp4 (45.3s, 1080x1920, 30fps, silent: she adds **Glamorous, Fergie ft. Ludacris**), cover.jpg (= the opening frame), timeline.json, match-cards-B.mp4 and match-cards-C.mp4 (the two other versions of the match-cards section). Builder scripts/social/goat_r2/reel_v3.py (`--variant B|C` renders the reel with that version; `--clip match` renders only that section).
Scenes: opening frame 0-2.6 · faces 2.6-6.6 · backs 6.6-10.0 · chest 10.0-13.0 · heirloom 13.0-16.2 · her own mat 16.2-19.4 · ...but I play the field 19.4-22.8 · match cards (A) 22.8-33.1 · CTA 33.1-38.3 · approved end card 38.3-45.3 (reel/v2/endcard.mp4, untouched).
Real Find Your Mat-ch: the CTA phone, the end-card phone, "Her soulmate" and the homepage hero all use screens captured from the LIVE app (1.25.18, ?set=year-of-the-goat, brand lock on) with scripts/social/goat_r2/fym_capture.py; the screen-to-screen swipe (card flies right with a heart, the phone never moves) is drawn over those real screens.

## 5. Launch-day site + profile updates (shown on the review page; NOT live)
- Instagram bio + link in bio + the auto-DM links: assets/social/year-of-the-goat-launch/launch-day-profile.txt.
- /links latest-album card: assets/links/v2/feature-year-of-the-goat.jpg (896x492) + album-year-of-the-goat.jpg; staged card HTML site/livepatch/links-goat-dec10/card.html (plum band; the words "now available" are left off), preview links-card-goat.png. On launch day: NEWSET in scripts/covers/holiday/links_build.py, pin + warm jsDelivr, paste.
- Homepage hero, Goat version: site/livepatch/home-hero-goat-dec10/hero-goat.html = the hero block as it is live on Dec 10 (rollback copy live-hero-dec10-rollback.html) with only its five asset URLs pointed at assets/albums/fym-band/year-of-the-goat/ (card-a.jpg, card-b.jpg = real app match cards; screen.mp4 + screen-poster.jpg = the real app swiping the Goat through Oh My Mahjong mats; frame.webp). Previews home-hero-goat-desktop.png / -phone.png. Replace <COMMIT> with the pinned commit at paste time. Builder scripts/social/goat_r2/site_pieces.py.

## Round 2: her point -> what changed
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

## Still open / flagged
- Rack lengths on the Racks card: Miss Mahjong 20 in is from their product page; Oh My Mahjong 18.5 in and My Fair 20 in are Tiffany's figures (3:29pm note), not re-read from those two stores.
- Oh My Mahjong's product page was read through the fetch tool (a summary with their phrases); the store's .json endpoint is behind a Cloudflare check from this workspace, so the wording above is their phrases, not a full verbatim copy.
- HQ: hq/social v42 (Goat item + Fri Dec 11 plan + posting checklist), posts/2026-12-11-year-of-the-goat-launch (her caption with the tag, Copy button), hq/now v374 (to-do text). Commits a895cbb9 + 3c0c0e29.
- The colour card still shows a GOLDENROD "wood glow" back chip and the old strip-style rack pictures (assets/racks/card/...): not in this pass's brief beyond the BIRCHWOOD rename.
- Find Your Mat-ch (rebuild lane): the app's match card prints a raw product title for one My Fair rack ("My Fair Mahjong MAHJONG RACKS | Premiu..."), and its Mat-ching step still says "Tiffany hasn't matched Year of the Goat yet". The review page's step 1 still reads the cached live version 1.25.15 (config/fym-live-cache.json), although 1.25.18 with the Goat is what the live page served during capture.
- Song sync is not locked (she lays Glamorous in herself).
- LoveShackFancy Fleur is shown among the Oh My Mahjong matches because it sits in her Oh My Mahjong batch (#15).

## Round 1 record (superseded)
docs/social/year-of-the-goat-review.md (12:35pm creative review of v1) describes reel v2 and the 13-slide round-1 carousel; those files were replaced by this round. reel/v2 keeps only the approved end card (endcard.mp4, end.png), its cover and timeline.
