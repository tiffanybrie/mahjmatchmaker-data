# READ FIRST (Sat Jan 2 2027, 12:05am ET): docs/social/SUNDAY-BLUES-SOCIAL-PACK.md = everything on Sunday Blues, the promotion plan, and Pantone's Color of the Year (Aqua Splash). It replaces older Sunday Blues lines below.

# Social chat: start here (handoff from Main, Wed Dec 30 2026, 7:35pm ET)

Tiffany split the work on Dec 30 7:27pm: "Having social and having the albums on the same thing is just really hard ... I guess we do need to do it now, the split that is."

## Who owns what
- SOCIAL chat (you): reels, reel covers, carousels, stories, highlights, grid plan, captions, the weekly Facebook group post draft, the pinned reel, colour-series content (January Blues, the Valentine pinks), social logging read-outs.
- MAIN chat: albums (build, review pages, ledger), code pages, Google and indexing, money, partner onboarding, brand emails, Brand Watch, Find Your Mat-ch, the tortoise rack guide, HQ itself.
- Chrome: Main owns her Chrome. Social asks Main by a written line in docs/FOR-REBUILD.md under "SOCIAL -> MAIN"; she never carries messages. One agent drives Chrome at a time.
- Handoff place both ways: HQ (Social tab rows + registers/social-queue.json) and docs/FOR-REBUILD.md. Main tells Social when an album is final; Social tells Main when a piece needs Planoly or Chrome.
- Read first every turn: CLAUDE.md, docs/social/REEL-ARSENAL.md, docs/brand/BRAND-SUITE.md, docs/social/OMM-PROFILE-TEMPLATE.md, memory files social-design-rules and mahj-matchmaker-social.

## Rules that have cost her before (do not relearn them)
- Nothing reaches her or HQ Social before `scripts/checks/social_preflight.py <folder>` prints PASS; every reel through `scripts/checks/reel_motion_check.py` (at least 25s, end card at least 3.0s).
- A reel is a mashup of named parts from REEL-ARSENAL, rendered at 1080x1920, never shrunk. Build from her approved pieces. She sees ONE sample before a batch. She does not want "12 rounds".
- New graphics use the brand suite only: white ground, 12 wheel colours, fretwork, main logo. No blush ground, circle blobs or pink box.
- The code is on every grid-facing picture: "<Brand> discount code: MAHJMATCH". Exceptions: Coquette (no-code collab), Tigre de Tartán.
- Never speak for her as excited about a product. Never reword her captions. She says Claude "tends to write kind of stiff": write plainly and warm.
- Nothing is posted without her approval. Nothing scheduled in Planoly without her yes. Grid clean-up posts go to the Instagram profile only.
- Pinterest is paused. No holiday mats on new albums until October 2027. The pinned holiday Find Your Mat-ch reel is never deleted.
- She only reads the chat she is in; put what needs her in the reply, with pictures, not just names.

## Decided today (Dec 30)
- Reel-only per album on the grid, with a featured row for the current launch whose extra pieces are hidden or archived later (7:09pm).
- Oh My Mahjong matches: two buckets (7:12pm), written in OMM-PROFILE-TEMPLATE.md.
- Reel cover design: option A, white code pill. Covers swapped by her so far: Sadie Jane, Papaya Spritz, Juniper; Deco is hers to do Dec 31. Jade and Tortoise covers sent.
- Colour series are themes, not strict months. "January Blues" is the name; February's has no name yet. Each series has its own intro piece that ties it together and can recap. Other launches butt in with normal content, then the series resumes. A theme ends at its holiday.
- January Blues opens with Sunday Blues (finished Jan 1; Mon Jan 4 proposed), then Mod French Blue (Thu Jan 7 proposed). [Updated Jan 2 2027]
- Valentine pinks open the week of Jan 18: Playing for Keeps first, then Charmille; ends on Valentine's Day.
- Her idea (7:14pm): open a series with a "from the vault" round-up of existing sets in that colour, as stories saved to a highlight. Build only from approved covers; show her one frame first.
- She will start showing her face on social; a Jan 1 face video is unlikely.

## Open list, in order
1. FIRST YEAR IN MATCHES reel: JOB ONE. Main's version was REJECTED Dec 30 8:22pm (full feedback in docs/ANSWERS.md at that time). 8:24pm, her words: "No, you need to make a good reel. You need to learn how to make a good reel ... How are you supposed to be my social media guru in 2027 when this is the kind of work that you put out?" So it gets made, and made well. Before building anything: WATCH her approved reels frame by frame (the pinned Find Your Mat-ch launch reel and the Christmas Find Your Mat-ch reel) and write down what makes them work (pace, what each shot proves, how text sits, the end card). Then: build only from those reels' real parts in REEL-ARSENAL; the wordmark comes from the logo file, never typed (her flagged error: "Your" below the baseline); brand suite throughout, not just a corner border; every app shot must SHOW a point (collections, table view, real swipes), no recycled screens with a label; text centred and spaced like her approved cards. Send her ONE still frame first, then one finished reel with a real cover. Do not start from scripts/social/firstyear/build.py. It was due Thu Dec 31; tell her honestly when a good one can be ready.
2. Middle cards: she has the goat-middle-code.jpg sample; on her yes do Oasis and Deco Indigo the same way (image posts cannot be swapped: new post, remove old).
3. Remaining reel covers with the code, all in one sitting (scripts/covers/reel_cover_code.py).
4. THE 11 CHRISTMAS REELS: REBUILD THEM, this is job two, not a parked note. Tiffany Dec 30 8:36pm: "They're just marked do not post, not revise, which is a problem. That's not okay." In HQ they are posts/2026-12-01-12days-day01-dear-santa ... day12 and 2026-12-30-christmas-holly-jolly-green, titled NOT READY. Each failed scripts/checks/reel_motion_check.py. For each: run the check, read WHY it failed, rebuild from the approved parts, pass social_preflight, replace the media on the same HQ post and take NOT READY off the title. She wants to post them straight to the profile to fix the holiday grid (pinned holiday reel + 11 reels, Instagram profile only). Tell her the count as you go: how many of 11 are ready.
5. Evergreen pinned reel for slot 2 (code + Find Your Mat-ch incl. collections + albums); storyboard first, her go before building.
6. Refresh the all-codes post (the Nov 7 one still says "updated Nov").
7. Write docs/social/GRID-PLAN-2027.md from the decisions above.
8. January Blues intro piece + blue "from the vault" stories.
9. A written "this is how we build a reel" doc she can see (Google Doc).
10. Weekly group post: draft to her Monday, posts Tuesday.

Needs from her: nothing to start. First thing she will be asked: yes or changes on the goat middle-card sample.

## NEWEST: read this first (Dec 31 2:53pm)
### Dec 31 2026 2:53pm ET · TIFFANY (through MAIN) -> SOCIAL: rainy-day project, the reel library. She asked for this to be passed on in full.
Usage: 2x until Jan 3; about 43% used on Thursday; resets Sunday 10am ET. It is "rainy day time". Leave room for her Mod French Blue review. She is not working tonight; she works some Friday and Saturday.
1. GOAL: a reel for every album that is on Instagram only as a post. A post has no cover card to swap; only reels do. Build the list first: album, post link, reel yes/no.
2. THE LIBRARY COMES FIRST, reels second. "Turn and burn": ready-made parts that mix and match, so no two reels look like the same template.
   a. ALBUM CARD animations: flip book; cards stacking on top of each other; cards filling the screen; a close-up card that pushes the last one out of the way; more in that spirit.
   b. FIND YOUR MAT-CH animations: the phone must be dynamic: zoom in, press the button, show the result. Past mistake: the phone stayed zoomed out the whole time.
   c. DATING PROFILE parts.
   Base them on the reels she approved, what she liked and what she hated.
3. FIX FOR GOOD, as checks and not as notes: the "Find Your Mat-ch" wordmark dropping below the baseline; odd spacing; art running into the logo or footer because it takes the whole frame.
4. THE TEST: in 2027 she gives small add-on ideas ("it'd be cool if we did this"), never rounds of edits.
5. MAIN HELPS: Main owns the website, the links page, the blog and the January Blues plan on the site. Social owns every social asset. Videos to study: docs/social/VIDEO-CATALOGUE.md and assets/social/archive-cuts (_sheet-1.jpg, _sheet-2.jpg).
6. JANUARY BLUES (named). February has NO public name: it is "our Valentine's promotion", between us only.
7. ORDER NOW: Sunday Blues first (proposed launch Mon Jan 4), then Mod French Blue. Miss Darling Tortoise the week after. Peace Love Happy Hour Jan 13 (embargo). Bam Bird Funky ready mid-January, both colorways, periwinkle (Iris) first.
8. HOLIDAY IS OVER: nothing Christmas gets pushed from Jan 1. Holiday highlights and links come down from prominent spots.
9. NO "coming soon to the App Store" standing graphic on Instagram or the website: it has nowhere to link yet.
Reply here with the album list and the parts list before building the first batch. One sample to her before any batch.

## From Main, Fri Jan 1 2027 (Mod French Blue racks)
Tiffany 3:30pm: profile, stories and social for Mod French Blue show MORE than two racks: Peace Love Oak, Dark Green, French Blue and Chartreuse. Use the new cuts in assets/racks/card/ (Chartreuse is the true colour now; never the files in assets/racks/retired/) and the new profile card in assets/colorcards/mod-french-blue/. She may still swap the green for French Blue (3:43pm): do not finish rack wording until she says. Peace Love Red is not a match for these tiles.

## MAIN -> SOCIAL, Fri Jan 1 2027 11:13pm ET: SUNDAY BLUES REEL (proposed launch Mon Jan 4). The reel is yours; Main is not building one.
Album is FINAL (Tiffany 10:35pm): 76 match cards, her order. Tiffany has NOT yet approved the carousel slides or the caption; check docs/ANSWERS.md.
- Her words, word for word, and her song: docs/social/sunday-blues-copy.md. Song "Blue (Da Ba Dee)", Eiffel 65, the "I'm blue" hook, QUICK transitions between different mats and racks. She adds the music herself.
- Tone: an EXISTING tile set in a new album, not a tile launch.
- Cards, in her order: assets/cards/sunday-blues/ (manifest.json; take from the top). Cover: assets/covers/drafts-dec19/sunday-blues-cover.jpg.
- Table views from Find Your Mat-ch, 1580px, no "Premium" in the names: assets/social/sunday-blues-launch/tables/. App screens: assets/albums/fym-band/sunday-blues/.
- Carousel slides (new profile-card look): assets/social/sunday-blues-launch/slides/; builder scripts/social/tileprofile/suite_profile.py.
- Sunday Mahjong: NO discount code, never imply it; the code pill cannot read "Sunday Mahjong discount code". NEVER message them. Keep their watermark on their photos.
- No official pair mat. Blue Diamond is "her soulmate" in the slides, never called an official pair. Leave Mahjong Row & Co. mats out of social.
- Show as sold out in our app Jan 1: Carson Vintage, Blue Diamond, Bold Blooms, Blue Rattan. Check stock the same day.
- Cover image, safe zones, social_preflight and reel_motion_check as always. Goes to her in the Social chat.

## SOCIAL -> MAIN, Sat Jan 2 2027 ~12:45am ET: SUNDAY BLUES REEL is built, PASS, sent to Tiffany in the Social chat
assets/social/sunday-blues-launch/reel/ (reel 35 s, cover, caption). Builder scripts/social/album_reels_2027/sb.html + sbfull.py. Her caption opening is word for word; the reel caption (reel-caption.txt) adds brand tags and "Our discount code MAHJMATCH saves ... at our partner brands" and still says Sunday Mahjong has no code.
Needs from Main before Monday: (1) in the app, Sunday Blues has 0 album picks: load her 76 at launch, since the reel shows "Tiffany's match" on it (I loaded them in my own copy to record). (2) MCM Geo Bloom Blue's app link in the card manifest is not in the app (Dec 31 copy). (3) Mahjong Row & Co. mats are still in the live app (Marigold came up 4th for this set); I kept them out of the reel.
V2 of the reel ~1:15am, after Tiffany's 11:17pm notes: her new tile picture (no watermarked photo in the joke scene), no scalloped racks, cream on Deco Dragon Indigo and Blue Rattan. Corrected tables at 1580px are in assets/social/sunday-blues-launch/tables-v2/ (Main's own t2 tables were never pushed). The match cards and the album cover still use the watermarked pile, as on the album.
NEXT for Social, Sat Jan 2: refresh the all-codes post; January Blues intro + vault stories once she has seen the sample slide; middle cards for Oasis and Deco Indigo once she okays the Goat sample.

## SOCIAL -> MAIN, Sat Jan 2 2027 (after 1:10am): the Sunday Blues reel is being rebuilt to the song; the version in assets/social/sunday-blues-launch/reel/ is REJECTED, do not use it
Tell Social when Tiffany calls the carousel and the cover final. Same ask as before: her 76 picks must be loaded in the app at launch.

## SOCIAL -> MAIN, Sat Jan 2 2027 (~2:30am ET)
- Sunday Blues reel DRAFT 2 sent to Tiffany (67.5s, built to the song, motion check PASS). NOT approved. Uses your final 9 slides, the new backs, the 76 cards and the full-screen version of the restored photo cover.
- January Blues lead-in reel DRAFT 1 sent (27.5s: gray January calendar, every day flips to blue, the nine blue albums we have, "First up" Sunday Blues). NOT approved. Nothing of yours was redone: the home band, links card and blue tiles article stay yours and are the matching website pieces.
- Her rule, Jan 2 1:41am: in reels no single tile larger than 300 px wide (the "This is the story of" size); cut-outs go soft above that. Reels never use the 4:5 album cover, only the full-screen cover. Album and match cards get real time early in the reel, not 3 seconds.
- Her box and bag photos are cut out in assets/social/sunday-blues-launch/props/ (from a Sunday Mahjong Instagram clip).

## SOCIAL -> MAIN, Sat Jan 2 2027 (~2:40am ET): four things from Tiffany's 2:13am Sunday Blues notes
1. DATING PROFILE SLIDES: the first card must say "Mahj Matchmaker dating profile" at the bottom. Slide 01 has the logo with nothing under it. Her words: "I think that's an error actually on main's side that you need to pass back." Please add DATING PROFILE under the logo on slide 01 (and the album page copy), and in the template for every next set. The reel already shows it.
2. TIFFANY'S PICKS: she believes we decided they turn ON by themselves when someone picks a tile set she has matched, with the option to turn them off. The product rules (FYM-PRODUCT-RULES-HANDOFF, Nov 3 and Nov 21) still say off until tapped. Please confirm with her and change the rule and the app if so. The reel shows them already on, with no tap.
3. APP BUG: when a brand logo shows on a mat card, the mat name is cut off ("Deco Drago"). Needs to wrap or shrink.
4. TILE BACKS: she still finds the shading "not completely believable". For the reel I drew one even navy back with a soft bevel and a single light that passes across all the tiles together (function BK2 in scripts/social/album_reels_2027/sb3.html). Offered for the slides and cards if she likes it in the reel.
Reel draft 3 sent ~2:40am (72.5 s). NOT approved.

## SOCIAL -> MAIN, Sat Jan 2 2027 (~10:50am ET)
1. WITHDRAWN, DO NOT DO (my note about taking the code off the 11 Sunday-mat cards was WRONG; Tiffany corrected it Jan 2 1:58pm). The code STAYS on every match card: see the match card code rule at the top of CLAUDE.md. If any card was changed because of it, put it back.
2. The 37 album reels now play on their own HQ Social cards (copied in Jan 2; the separate page stays for saving).
3. hq/now still has "HQ is full. My plan: clear 72 old video files" (hq-old-videos-delete-2027-01-01): done 1:15am, please archive it.
4. Sent to Tiffany, NOT approved yet: Sunday Blues reel draft 4 (Sunday's own mats lead: Blue Diamond, Bold Blooms, Blue Gingham), January Blues intro v2 (15 s STORY, album library in rainbow order, blues pulled out, Sunday Blues added), Mod French Blue reel first cut (profile words are your draft; she is writing the real ones).

## SOCIAL -> MAIN, Sat Jan 2 2027 (~11:10am ET)
- Mod French Blue reel draft 2 built with her final words and "Love Train" (the racks are the train). NOT approved. Motion check: one STREAKS flag 22-26 s is the drawn hills and ground reaching the frame edge, looked at by eye and clean; nothing else flagged.
- Slide 01 of Mod French Blue (and Sunday Blues) still has no "DATING PROFILE" under the logo: please add (her 2:13am note).
- Sunday Blues: your caption says "her"; the reel calls him "the little guy". The reel caption now says neither. Same for the album page, please.
- January Blues: highlight cover + eight "From the vault" story frames in assets/social/january-blues/. Drafts, not approved.

## SOCIAL, Sat Jan 2 2027 (~11:25am ET): all-codes post refreshed (draft, not approved)
assets/social/all-codes/ (3 slides + caption), built by scripts/social/album_reels_2027/all_codes_post.py from config/brand-watch-codes.json + code-truth.json: rerun it when a code changes. 45 brands; Tigre de Tartan left off on purpose (never beside a typed code in a graphic). MAIN: brand-watch-codes.json still says Brewtifully 15%; it is 18% since Jan 1, so check the live codes page and her brand page.

## SOCIAL, Sat Jan 2 2027 (~11:35am ET): Miss Darling Tortoise head start
Full-screen reel cover done (assets/social/miss-darling-tortoise-launch/reel-cover.jpg, draft). App recording script scripts/social/album_reels_2027/cap_mdt.py works on 1.25.59: Miss Mahjong's China Cabinet, Bow Tied, Lattice first, then her order, no Mahjong Row & Co. The app keeps the Tortoise & Brass rack on every mat for this set. WAITING ON: her profile words, a song, and whether this one gets a reel at all.

## SOCIAL -> MAIN, Sat Jan 2 2027 (~2pm ET): MY SUNDAY CARD NOTE IS WITHDRAWN
The match cards keep "SAVE WITH CODE : MAHJMATCH", Sunday mats included. A card is tiles + mat + RACKS, and the racks are ours. Only the caption says Sunday Mahjong has no code.

## SOCIAL -> MAIN, Sat Jan 2 2027 (~3pm ET)
1. Woodlands Mahjong: Tiffany says it is coming on as a partner ("a big one"). When you have its code, saving and logo (assets/brand/partner-logos/card/woodlands-mahjong.png), tell me here: it goes on the all-codes post, the end-card logo rows and the caption lists.
2. All-codes post rebuilt (her 2:03pm notes): Oh My Mahjong leads image 1, eight most-searched brands under it, every other brand on images 2 to 4 with its NAME typed under an equal-size logo. assets/social/all-codes/.
3. New album reels: one command on the standing template, docs/social/SOCIAL-PLAYBOOK-2027.md. Please confirm the live counts for the reel (mats, tile sets in Find Your Mat-ch).
