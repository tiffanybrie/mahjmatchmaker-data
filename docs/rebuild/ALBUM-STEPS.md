# Album steps: the whole album, start to true launch (Tiffany, Dec 9 2026, her words in quotes)

"An album's finished when I can actually launch it on social media and to the Facebook group public post." Social is PART OF ALBUM CREATION, not a job after it. Nothing goes on the site before she sets the launch date ("we've had things where things launch silently... I can't really launch it without the social media assets").
The album's row in the album ledger is the list (rule 28: keep working; done / blocked / scheduled only).

## A. Build the album (Claude, with her)
0. color_card + faces (before picks). Tiffany Dec 10 (Goat review), "I have mentioned this but it does not seem to take":
   - The album makes TWO colour pieces, in this order: (1) the COLOR CARD, at album creation; (2) the DATING-PROFILE CAROUSEL, which carries its own colour-wheel graphic, after the album is complete. The large colour-WHEEL card is RETIRED: never built, never on the review card, never on the album page (album_gate [10e] fails a page block with a wheel; build_review no longer needs wheel_img).
   - Face picks are the GENERAL tile with a GENERIC label: "Flower coin dots", not "9 dot flower coin"; "Flowers", not "pink flower"; show a range of the flowers where possible. Exception: a tile with its own graphic keeps its own name (e.g. "1 Bird Bam").
0b. review_on_hq_albums (Tiffany Dec 10 10:53am: Year of the Goat round 2 was sent but never showed on her HQ Albums tab; it went to hq/now only). Every time a review page is SENT or REPUBLISHED (round 1, 2, any round), the SAME run: records review.url + review.sent / review.round<N>_sent in config/album-records/<set>.json; adds or updates the album's row in HQ hq/albums rows[] {name, link, need, date, you:true} and its items[] entry {stage "review-sent", round, set, link}, rowsAt + updatedAt = now (`python3 scripts/albumreview/hq_albums.py plan <set>`); then `hq_albums.py mark <set> --version <hq/albums version>`. Check: album_gate [10g] "review page not on HQ Albums" (front door, rebuild sweep); ledger column review_on_hq_albums.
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
7. social_approved_by_her (review on the card).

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
