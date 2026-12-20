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
