# Year of the Goat (Oh My Mahjong): launch kit, for the reviewer (Dec 10 2026, Main's helper)

For posting **Fri Dec 11** after Tiffany's OK on the review page (https://claude.ai/artifact/VgpzmV33BfyPFPxaNYsvdF, top section "Social drafts"). Nothing is posted or scheduled.
Direction followed: Tiffany 11:24am review notes + 11:34am copy (docs/social/year-of-the-goat-copy.md, used word for word) + 11:52am creative direction (OMM repost, versatile angle, OMM leads, show the jokes, tiles next to the match cards).

## Her order (the source for every asset)
scripts/albumcard/specs/year-of-the-goat_dec09.json = assets/cards/year-of-the-goat/manifest.json order (review db v577).
OMM batch #1-21 (Year of the Goat mat #1; #15 LoveShackFancy Fleur is in her OMM batch), non-OMM #22-58, Sophie Clima Pink Orchids (put back) #59, holiday 5 after.
Reading of her note "Top 8 are #1-4 OMM and #1-14 non OMM": "#1-14" read as a typo for #1-4 of the non-OMM batch, since Top 8 must be 8 mats:
- **Top 8** = #1-4 (Year of the Goat, Anastasia, Flor de Oro, Chantilly) + #22-25 (Haven, Daphne, Viola, YOTD Raspberry).
- **Top 12** = #1-6 (+ Vivara, Year of the Horse) + #22-27 (+ Livy, Lavender Garden Party).

## 1. Dating-profile carousel (11 slides, 1080x1350): assets/social/year-of-the-goat-launch/intro-framed/
Builder: scripts/social/tileprofile/intro_framed.py year-of-the-goat (profile config/profiles/year-of-the-goat.json). Order in the profile's `carousel_order`.
| File | Shows | Why |
|---|---|---|
| 1.jpg | Profile card: name, "Dating Profile", Interests pills, MY TYPE / RELATIONSHIP STATUS / MOST LIKELY TO | Her words verbatim (card: assets/colorcards/year-of-the-goat/00-year-of-the-goat-mahjong-tiles-profile-d-card@2x.png; photo OMM 11-Tile_Yoga_c) |
| 1b-52-shades.jpg | "All 52 shades of her" + her line quoted, OMM's faces layout photo close up | Shows the joke "all 52 shades of me" = the colourful faces |
| 1c-her-baggage.jpg | "Her baggage" + her line quoted, the lavender lacquered chest (OMM photo, cut out, no box) | Shows the joke "baggage ... lavender lacquered chest" |
| 2.jpg | Her colors: split photo (white face / oak back labelled), colour wheel notes | Template slide; the wood + colour angle |
| 3.jpg | Her faces: the approved backs/faces split + main and supporting colour chips | Template slide |
| 4.jpg | Her best features: her face picks (goat joker + peacock, flowers, green dragon, 9 dot), 2x cutouts | Her round-2 face picks |
| 5.jpg | Racks she's into: MFM Macaron Purple + Miss Mahjong Cornflower Blue Scalloped, her rack disclaimer verbatim, "Her walls" photo | Her tile racks + disclaimer |
| 6.jpg | Her soulmate: the Year of the Goat mat with the Goat tile circle; "It's complicated. I came with my own mat. 💅" | Shows the joke "I came with my own mat" |
| 6b-play-the-field.jpg | Her top Oh My Mahjong matches #1-4 | Top 8, OMM leads |
| 6c-play-the-field-2.jpg | Her top matches from more brands #22-25 | Top 8, her order |
| 7.jpg | She's been MAT-ched end: fan of her #2 + #3 cards and the cover, Comment MATCH, code line | Her caption's keyword |
Caption: assets/social/year-of-the-goat-launch/ig-caption.txt (= her caption, verbatim). Tags/collab: @ohmymahjong in Planoly's Tag people + collaborator invite (not added to her caption text).
Field images (mat photo + Goat tile circle, because the Goat is not in live Find Your Mat-ch yet): assets/social/year-of-the-goat-launch/field/ (+ top12.json).

## 2. Story version: assets/social/year-of-the-goat-launch/intro-story/frames/
story-1, story-1b-52-shades, story-1c-her-baggage, story-2..6, story-8 (= 6b), story-9 (= 6c), story-7. 1080x1920, card inside the safe band (top 250 / bottom 340 clear).

## 3. Middle post: assets/social/year-of-the-goat-launch/middle/
top12.jpg (1080x1350) + top12-story.jpg (1080x1920). Builder scripts/social/middle/top12_grid.py. Her Top 12 around the Goat tile circle, numbered with HER album numbers (1-6, 22-27), Comment MATCH, code line. Mats are the brands' own photos (not match cards).

## 4. Reel: assets/social/year-of-the-goat-launch/reel/v1/
year-of-the-goat-reel.mp4 (35.7s, 1080x1920, 30fps, silent: she adds **Glamorous, Fergie ft. Ludacris**, song.txt). Builder scripts/social/reels/goat_reel_build.py; frames in reel/v1/frames/.
Sequence: cover (her album cover pick, tall) 1s -> faces close-up + "52 Pantone colors, exquisite floral details..." -> the chest + "...and a lavender lacquered chest." + "Some dates bring flowers. This one brings an entire heirloom." -> natural wood backs (OMM photo) + "52 colors on natural wood: she goes with everything." (the versatile angle, our line) -> her own mat + her quote -> "But we're not letting a little commitment stop us from exploring other mahjong mat and rack combinations." -> **all 21 of her OMM match cards in her order** (tiles on every card), labelled "Her Oh My Mahjong matches n of 21" -> Find Your Mat-ch plug + Comment MATCH + code -> the approved animated end card (scripts/social/reels/set_endcard.py = the Deco/Beaumont end card with only its set line swapped; 7s).
Safe zones: all text between y=260 and y=1580. Cover: cover.jpg (= assets/covers/albums/reel-tall/year-of-the-goat.jpg). Caption = her caption.
Not in this reel: real Find Your Mat-ch swipes of the Goat (the Goat is not in the live app until the rebuild's 1.25.18). Her direction says an app moment is welcome, not required; the plug is a designed frame.

## 5. Facebook group public post
assets/social/year-of-the-goat-launch/group-post.txt + group-post-images.txt (cover, profile card, Top 12, chest). Posts only after her OK AND once the album page is live (the post links it).

## 6. Email
site/email/build.py entry new-album-year-of-the-goat (approved album template); preview site/email/shots/new-album-year-of-the-goat.png. Sent by Claude on launch day.

## Album pieces this kit uses
- Cover: assets/covers/albums/00-year-of-the-goat-mahjong-tiles-cover.jpg (her pick: backs/faces split; note the split is 700px tall, so the background is a soft upscale behind the panel).
- Colour card (her first 3 mats): assets/colorcards/year-of-the-goat/.
- Album page block (staged, undated): site/livepatch/year-of-the-goat-album-dec10/year-of-the-goat-codeblock.html.

## Known gaps for the reviewer
- No Find Your Mat-ch Table-view images of the Goat (not in the live app); play-the-field slides use mat photo + tile circle instead.
- Email preview footer shows the generic renderer's tagline line; the real Squarespace send uses the approved template (no tagline).
- dragon-red hi-res face fails face_cutout's edge gate (the dragon's art reaches the tile edge); it is not used in the kit.
