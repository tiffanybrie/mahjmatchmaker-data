# Album steps: the whole album, start to true launch (Tiffany, Dec 9 2026, her words in quotes)

"An album's finished when I can actually launch it on social media and to the Facebook group public post." Social is PART OF ALBUM CREATION, not a job after it. Nothing goes on the site before she sets the launch date ("we've had things where things launch silently... I can't really launch it without the social media assets").
The album's row in the album ledger is the list (rule 28: keep working; done / blocked / scheduled only).

## A. Build the album (Claude, with her)
1. match_cards_final
2. profile_cards_final
3. ordered_by_her: she goes through the album and ranks it. Social pulls from the TOP-RANKED matches, so B cannot start before this.
4. fym_wired: the set and picks are in Find Your Mat-ch.
5. album_opens_set_in_fym: the album page opens THIS set in Find Your Mat-ch, and back.

## B. Social, on the same album review card (Claude drafts, she reviews there)
"Album's done, show me your best draft of social cards." Everything goes back onto the ALBUM REVIEW CARD, one place.
6. social_drafts_on_review_card, all four:
   - dating-profile CAROUSEL (template: Oh My Mahjong brands have their own template; other brands get as close as their photos allow)
   - STORY version of the carousel
   - MIDDLE CARD post (a feature; what it is gets worked out per album)
   - REEL: cover card, caption, suggested song
   She may bring dating-profile wording from elsewhere ("here's your dating profile verbiage"); Claude puts it into the template.
   REQUIRED before anything in step 6 reaches her (added Dec 11 2026, docs/social/LAYOUT-RULES.md): `python3 scripts/social/layout_lint.py --format story|reel|story-link|feed <every image and video>` must PASS (builders write the text line boxes with scripts/social/textfit.py), videos go through scripts/social/reels/encode_hq.py, and every reel ships with reel-for-story.mp4 + its link-sticker preview. A FAIL is fixed first; her review is for taste.
7. social_approved_by_her (review on the card).

- colorcard_top3_final (Tiffany Jan 1 2027 10:35pm, REQUIRED last step): after her final order, set the color card's three mats to the first three of her order, rebuild the card, then `python3 scripts/checks/colorcard_top3.py <set>` must PASS before the album goes live. Interim rounds may leave it alone.
- album_page_undated: the page carries no dates, year, launch wording or launch pill anywhere (Tiffany Dec 9 3:10pm, permanent); `python3 scripts/checks/album_launch_wording.py` PASS. WRITTEN EVERGREEN from the first draft (Tiffany Dec 18 5:45am): no launch note in the pill, intro, takes, FAQ data or footer, because nobody comes back to change it (Juniper and Sadie Jane carried theirs five weeks). After the page is live: `python3 scripts/checks/album_no_dates_live.py` PASS. The launch date lives in this ledger, never on the page.

## C. Ready to launch (she decides)
8. launch_date_set_by_her: only she clears an album for launch and picks the date. No page goes live before this.
9. carousel_on_album_page: the approved profile carousel is ON the album web page (before, it only went to posts and never reached the site).

## D. Launch day (true launch)
10. album_page_live (+ hub, brand page, /links, indexing by the indexing task only)
11. carousel_posted_planoly (Claude posts or schedules; no music)
12. carousel_story_posted_planoly (Claude)
13. middle_card_posted_planoly (Claude)
14. reel_in_hq_social: reel + caption + cover + suggested song in the HQ Social tab. SHE posts reels (she adds the music).
15. fb_group_public_post
16. email_sent ("an email has yet to go out about any of these albums")

## Paused
- PINTEREST: no Pinterest assets are made until Pinterest gets an overhaul ("every one of them is not good and they're not getting posted"). Not a step; not a failure.

## Gate
- FAIL "launched silently": album page live while launch_date_set_by_her, social_approved_by_her or carousel_on_album_page is not done.
- FAIL: launch date passed and any D step not done.

## Old rules this replaces (CLAUDE.md on partner-catalogs-sqsp, to change at the rules switch-over)
- "PLAIN POSTS, NO CUTE COPY ... tile 'dating profiles' ... retired" (Nov 10): CORRECTED by Tiffany Dec 9: "dating profiles aren't retired... the dating profile cards are 100% part of the social media launch." What changed was the FOCUS: comedic dating-themed reels (e.g. the Papaya Spritz reel) did not land well and took a long time to get through creative, so those are not a focus. The dating-profile CARDS (the carousel) are a required launch post.
- "WHEN THERE'S NO TASK ... Pinterest: are the boards full, 2+ weeks queued?" and "pins auto-post": PAUSED until the Pinterest overhaul.
- "SHE REVIEWS SOCIAL IN PLANOLY, NOT HQ" (Nov 3) and "Planoly carries every post": REPLACED by her Dec 8-9 flow: review on the album review card; reel to HQ Social; Claude posts carousel, story and middle card via Planoly.
- "ALBUM LAUNCH = ANNOUNCED" and "ONE ALBUM A WEEK": kept; ALBUM-STEPS.md is the step list.

## Review page rule added Dec 19 2026 (Tiffany 7:54pm: "you didn't give me cards for the ones that I had told you I wanted in so I couldn't finalize the order. Correct this for next time.")
Whenever a review page is rebuilt or updated for ANY reason while her saved answers hold put-backs ("putin") or "Missed one?" adds, those items get real cards in that same rebuild, placed at the end of her saved order and marked NEW, so she can drag them into place. Check before publishing: every id in review/<set> putin + adds has a card file in the page. A page that shows a put-back only as a Left-out thumbnail is not ready to send. (Dec 19 miss: Main added 13 new cards mid-round to Oasis and kept her 3 put-backs as flags only.)

## Review page rules added Dec 28 2026 (Tiffany 1:41pm)
1. DONE IS CHECKED. HQ doc hq/openReviews lists every open review page (slug, doc, round, doneSeen). Main reads each listed doc's `done` first on every wake and before answering an album message; done + not doneSeen = apply and build the next round that turn, then set doneSeen. Add a page the moment it is sent; raise its round after a rebuild. (Miss Darling round 1 sat Done from Dec 27 11:15pm to Dec 28 1:41pm unseen.) A scheduled version is written in docs/albums/DONE-CHECK-TASK.md and waits on her yes.
2. GROUP LABEL. Every mat recommended in Tiles & Tablescapes or any other Facebook mahjong group says "Recommended in <group>" on its review card. Source: config/tnt-recs.json recs + other_groups[].recs; build_review.py adds it. No recs found = the page's "what changed" list says so.
3. LEFT OUT = CLOSE CALLS ONLY. A left-out mat shows only with "borderline": true and its OWN one-line reason (what is close, why it is out). Never a generic reason, never an obvious mismatch. Her own removals always show. build_review.py enforces it.
4. ONE VIEW. Cards / Grid switches the whole page, holiday included.
5. NO HOLIDAY MATS on new albums from now until October 2027 (they may not be for sale). Miss Darling keeps the ones she picked. Holiday matches get added in October. Archive: https://claude.ai/artifact/9HA3zd2FfSAnVm7RAym7Cw
6. RACK LENGTH. config/tile-rack-fit.json: no Oh My Mahjong or 18.5" racks with Miss Mahjong tiles; album_build.py refuses the card.

## Dec 28 2026, 2:17 to 2:35pm (Tiffany, Miss Darling Tortoise round 2)
- **The app and the album must agree.** Every mat in Find Your Mat-ch's first 60 for the set is looked at: in the album, or in Left out with a reason. `scripts/checks/album_fym_top.py <set>`; build_review.py refuses the page until it passes.
- **Best match wins, wherever it comes from** ("It doesn't matter where they come from"): partners first, then Etsy, Amazon, the wider web. Not being a partner (Mahjong Row & Co.) is never a reason to leave a mat out of an ALBUM. (Social posts keep the partner rules.)
- **No fonts, no cards.** gen2.py refuses when assets/fonts is not checked out (cards had come out in Times).
- Greys count as a match: pull.py's score ignores greys and creams, so a gray toile scored zero. The app check above covers it.
- Racks: neutral that works with every mat leads; the brand's own styled pairing (e.g. Pistachio, Peony) is for social posts so the brand will share.
- Read her page's `anything` box and `putin` before every rebuild, even when Done is not tapped.

## Non-partner look, every album (Tiffany Jan 1 2027 4:36pm: "I rarely see a Tala Mahj mat ... check to see if that's true")
True: of 274 good non-partner matches picked by eye on Jan 1, 244 had never been looked at, and the Dec 20 batch carried one copy-paste reason. So:
1. Before a review page is built, look at ALL year-round non-partner mats (ShopMy: Tala Mahj, Etsy, Amazon, Mahj & Moon, Betty June, Luna EK and the rest) on picture sheets beside the tiles, not only the color shortlist.
2. Each one left out on sight gets its own reason. One sentence pasted on many rows is not a look.
3. Picks of Jan 1 for 24 albums: config/nonpartner-run-jan01.py (numbers in config/nonpartner-run-jan01-idx.json). Albums in the works take them as cards in their next round, marked NEW; posted albums only what she hearts on https://claude.ai/artifact/1Aj6nNi7JUWUCZ5vya2R1a (db review/missed-mats).
