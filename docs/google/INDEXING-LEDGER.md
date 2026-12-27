# Indexing ledger: every "Request indexing" click, accepted or refused
Owner: Main (Fable). Rule: CLAUDE.md "INDEXING REQUESTS: ONE OWNER". Limit: about 11 accepted in any rolling 24 hours.
One line per request, written in the same step as the click. Times are ET. Result is OK or REFUSED.
Lines marked `~` have an approximate time (rebuilt Dec 7 from docs/google/00p3; the run's start/end is known, not each click).
Not yet compiled: Nov 24 to Dec 2. Dec 3 lines marked UNCONFIRMED were logged as planned, each confirmation not re-read.

| when (ET) | page | who | result | note |
|---|---|---|---|---|
| 2026-12-03 05:17 | /oh-my-mahjong-discount-code | Main | OK | crawled 05:20 |
| 2026-12-03 06:05~ | /tigre-de-tartan-discount-code | Main | OK | |
| 2026-12-03 07:05~ | /spools-discount-code | Main | OK | |
| 2026-12-03 11:00~ | /lemondrop-mahjong-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:00~ | /bird-bam-tiles-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:00~ | /brewtifully-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:20~ | /my-fair-mahjong-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:20~ | /peace-love-mahjong-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:30~ | /anders-ruff-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:30~ | /hip-hip-mahjong-discount-code | Main | OK | UNCONFIRMED |
| 2026-12-03 11:50~ | /beaumont-mahjong-tile-matches | Main | OK | new page; log: "that makes 11" |
| 2026-12-04 12:15~ | /mahjilune-discount-code | daily task | OK | |
| 2026-12-04 12:25~ | /mahjong-register-discount-code | daily task | OK | |
| 2026-12-04 12:35~ | /virora-mahjong-discount-code | daily task | OK | |
| 2026-12-04 12:45~ | /amanda-toppe-discount-code | daily task | OK | |
| 2026-12-04 12:55~ | /yolo-mahjong-discount-code | daily task | OK | |
| 2026-12-04 13:05~ | /mahjong-by-si-discount-code | daily task | OK | |
| 2026-12-04 13:15~ | /amahj-discount-code | daily task | OK | |
| 2026-12-04 13:25~ | /mahj-pit-discount-code | daily task | OK | |
| 2026-12-04 13:32~ | /mahjong-studios-discount-code | daily task | OK | |
| 2026-12-04 13:40~ | /mahj-squad-discount-code | daily task | OK | |
| 2026-12-04 13:50~ | /sweet-jojo-mahjong-discount-code | Main | OK | new page |
| 2026-12-05 11:44 | /mac-and-miller-mahjong-discount-code | Main | REFUSED | too early: Dec 4 requests still inside 24h |
| 2026-12-05 12:10~ | /mahj-mood-discount-code | daily task | REFUSED | too early; run then quit for the day |
| 2026-12-06 15:10~ | /bam-bird-boutique-discount-code | daily task | OK | time of day not in log |
| 2026-12-06 15:15~ | /mini-mahjer-discount-code | daily task | OK | |
| 2026-12-06 15:20~ | /mahj-mood-discount-code | daily task | OK | owed from Dec 5 |
| 2026-12-06 15:25~ | /mac-and-miller-mahjong-discount-code | daily task | OK | owed from Dec 5 |
| 2026-12-07 15:10~ | /bam-lets-mahjong-discount-code | daily task | OK | run 15:07-15:38 |
| 2026-12-07 15:13~ | /bespoke-mahjong-discount-code | daily task | OK | |
| 2026-12-07 15:16~ | /charleston-mahjong-club-discount-code | daily task | OK | |
| 2026-12-07 15:19~ | /bird-and-bamboo-discount-code | daily task | OK | |
| 2026-12-07 15:22~ | /britt-mills-discount-code | daily task | OK | |
| 2026-12-07 15:25~ | /lets-mahj-on-discount-code | daily task | OK | |
| 2026-12-07 15:28~ | /mahj-and-vine-discount-code | daily task | OK | |
| 2026-12-07 15:31~ | /middle-and-main-mahjong-discount-code | daily task | OK | |
| 2026-12-07 15:34~ | /splash-of-color-discount-code | daily task | OK | |
| 2026-12-07 15:38~ | /lets-be-besties-discount-code | daily task | OK | |
| 2026-12-07 17:14 | /oh-my-mahjong-discount-code | Main | OK | after 17:10 save |
| 2026-12-07 17:16 | /faq | Main | REFUSED | too early: 11 inside 24h |
| 2026-12-08 15:49 | /faq | Main | OK | first request; last crawl before: N/A (Discovered, not indexed) |
| 2026-12-08 15:49 | /faq | indexing task | OK | SECOND request same minute as Main's line above (two sessions both clicked; Google says repeat submits do not change queue). Counts as a slot. |
| 2026-12-08 15:54 | /royal-mahjong-society-discount-code | Main | OK | both saves 15:52, five spots December 8; last crawl before: Dec 3 8:49pm |
| 2026-12-08 15:59 | /soiree-all-day-discount-code | Main | OK | both saves 15:57, five spots December 8; last crawl before: Dec 4 9:12am |
| 2026-12-08 16:03 | /yellow-mountain-imports-discount-code | Main | OK | both saves 16:01, five spots December 8; last crawl before: Dec 2 4:36pm |
| 2026-12-08 16:18 | /oh-my-mahjong-discount-code | Main | READ ONLY | no request; last crawl Dec 7 4:52pm = before the Dec 7 5:10pm save (Google has not re-read that save yet) |
| 2026-12-09 15:53 | /noli-june-discount-code | indexing task | OK | both saves ~15:50 (code block twice: swap + stray FAQ date, then SEO description), five spots December 9, standard check PASS; last crawl before: Nov 29 8:53am |
| 2026-12-09 15:56 | /mah-jongg-maven-discount-code | indexing task | OK | both saves ~15:55, five spots December 9, standard check PASS; last crawl before: Dec 9 1:27pm (before the save) |
| 2026-12-09 16:55 | /oh-my-mahjong-discount-code | Main | READ ONLY | no request; last crawl STILL Dec 7 4:52pm (before the Dec 7 5:10pm save, 2 days unread despite the 5:14pm request); indexed, canonical OK. Same day OMM dropped out of the AI Overview (1pm check). |
| 2026-12-10 15:49 | /oh-my-mahjong-discount-code | indexing task | READ ONLY | no request; last crawl STILL Dec 7 4:52pm (before the Dec 7 5:10pm save, 3 days unread); indexed. Work list empty: Averill, i-love-mahj, sunday-mahjong, the-mahjong-press, wren-mats are hand work (docs/OVERDUE.md for Main). |
| 2026-12-14 15:50 | /wren-mats-discount-code | indexing task | OK | rebuilt to standard Dec 14 (Main), five spots December 14, standard check PASS; last crawl before: Dec 4 6:10am |
| 2026-12-14 15:51 | /i-love-mahj-discount-code | indexing task | OK | rebuilt to standard Dec 14 (Main), five spots December 14, standard check PASS; last crawl before: Dec 8 10:26am |
| 2026-12-14 15:52 | /year-of-the-goat-mahjong-tile-matches | indexing task | OK | new album page, first request (Goat launch lane, saved Dec 11); last crawl before: Dec 12 10:15am (already indexed) |
| 2026-12-14 15:53 | /mahjong-tile-matches | indexing task | OK | edited hub (Goat card added first + Purple grid), Goat card live on page (curl); last crawl before: Dec 6 8:59am. Times of the 4 lines above corrected to the system clock (first draft lines ran 1-3 min ahead). |
| 2026-12-14 15:58 | /oh-my-mahjong-discount-code | indexing task | READ ONLY | no request; last crawl STILL Dec 7 4:52pm (7 days unread; before the Dec 7 5:10pm save); indexed |
| 2026-12-15 01:07 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 14 real edit (Goat added, 7 date places Dec 14, curl-checked 7 hits); last crawl before: Dec 15 12:15:14am (already after the save). Slots check 4 of 11 before click. |
| 2026-12-15 01:09 | /averill-mahjong-discount-code | indexing task | OK | first request ever (live, verified December 10, 2026, 9 date hits by curl); last crawl before: Nov 23 2:40pm |
| 2026-12-15 01:10 | /maison-mahj-discount-code | indexing task | OK | no save (page as is, five spots December 3, 2026); never-indexed gap, no request since Dec 3; last crawl before: Dec 3 2:13pm |
| 2026-12-15 01:11 | /the-mahjong-press-discount-code | indexing task | OK | no save (live page, December 10, 2026 x7 by curl); no request since Dec 3; last crawl before: Nov 30 6:15pm |
| 2026-12-15 01:12 | /miss-mahjong-discount-code | indexing task | OK | no save (live page, December 1, 2026 x10 by curl; weekly re-date still due, Main hand edit); never-indexed alarm cleared; last crawl before: Dec 9 4:20am |
| 2026-12-17 15:44 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 17 3:39pm real edit (Emerald + Sorbet tiles, Birdie Green + Imperial mats, 7 date places December 17, 2026, curl-checked); last crawl before: Dec 15 1:07:31am. Slots check 0 of 11 before click. |
| 2026-12-17 15:46 | /bam-bird-boutique-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (New or restocked section, 9 date hits December 15, 2026 by curl, standard 46/46); last crawl before: Dec 6 12:17:02pm. Slots 1 of 11 before click. Note: a stray second OMM test dialog was opened by mistake at ~15:48 and CANCELLED before it completed; no second OMM request made. |
| 2026-12-17 15:47 | /miss-mahjong-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x10 by curl, standard 46/46); last crawl before: Dec 15 1:12:31am. Slots 2 of 11 before click. |
| 2026-12-17 15:48 | /my-fair-mahjong-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x7 by curl, standard 46/46); last crawl before: Dec 17 9:18:34am (Google had already re-read it after the Dec 15 save). Slots 3 of 11 before click. |
| 2026-12-17 15:49 | /anders-ruff-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x7 by curl, standard 46/46); last crawl before: Dec 15 11:28:17am. Slots 4 of 11 before click. |
| 2026-12-17 15:50 | /mini-mahjer-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x9 by curl, standard 46/46); last crawl before: Dec 15 5:14:55pm. Slots 5 of 11 before click. |
| 2026-12-17 15:51 | /peace-love-mahjong-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x7 by curl, standard 46/46); last crawl before: Dec 15 12:42:27am. Slots 6 of 11 before click. |
| 2026-12-17 15:52 | /hip-hip-mahjong-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x7 by curl, standard 46/46); last crawl before: Dec 17 6:59:53am (Google had already re-read it after the Dec 15 save). Slots 7 of 11 before click. |
| 2026-12-17 15:53 | /mahj-mood-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x7 by curl, standard 46/46); last crawl before: Dec 16 5:59:40am. Slots 8 of 11 before click. |
| 2026-12-17 15:55 | /virora-mahjong-discount-code | indexing task | OK | Dec 15 weekly re-date real edit (December 15, 2026 x9 by curl, standard 46/46); last crawl before: Dec 15 2:19:29pm. Slots 9 of 11 before click. |
| 2026-12-17 15:56 | /charleston-mahjong-club-discount-code | indexing task | READ ONLY | no request; indexed, last crawl Dec 7 3:23:27pm, canonical OK (user-declared = Google-selected = inspected URL). |
| 2026-12-17 15:56 | Sitemaps report | indexing task | READ ONLY | no request; https://www.mahjmatchmaker.com/sitemap.xml Success, submitted Dec 7, last read Dec 17, 145 discovered pages; old https://mahjmatchmaker.com/sitemap.xml (no www, submitted Mar 19, last read Mar 21) still shows 1 error, 13 pages. |
| 2026-12-17 15:56 | Manual actions | indexing task | READ ONLY | no request; No issues detected. |
| 2026-12-19 12:53 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 19 real edit (Juniper + Lotus Cove added, 7 date places December 19, 2026, curl-checked, standard 46/46); last crawl before: Dec 17 3:44:45pm. Slots 0 of 11 before click. Sitting started 12:5x ET by system clock. |
| 2026-12-19 12:54 | /maison-mahj-discount-code | indexing task | OK | Dec 19 9:05am real edit (Dark Wood Racks photo, Empire State of Mahj featured card); no date change; last crawl before: Dec 15 1:10:08am. Slots 1 of 11 before click. |
| 2026-12-19 12:55 | /mah-jongg-maven-discount-code | indexing task | OK | Dec 19 12:30am real edit (FAQ line with the real discount, visible FAQ + FAQ data); dates untouched; last crawl before: Dec 9 3:56:28pm. Slots 2 of 11 before click. |
| 2026-12-19 12:56 | /splash-of-color-discount-code | indexing task | OK | Dec 19 12:30am real edit (FAQ line with the real discount, visible FAQ + FAQ data); dates untouched; last crawl before: Dec 14 8:49:29pm. Slots 3 of 11 before click. |
| 2026-12-19 12:56 | /mahj-mood-discount-code | indexing task | OK | Dec 18 12:35pm real edit (curiosity-line test sentence); date untouched; last crawl before: Dec 17 3:53:45pm. Slots 4 of 11 before click. |
| 2026-12-19 12:57 | /mac-and-miller-mahjong-discount-code | indexing task | OK | Dec 18 12:35pm real edit (curiosity-line test sentence); date untouched; last crawl before: Dec 18 12:10:16pm. Slots 5 of 11 before click. |
| 2026-12-19 12:59 | /charleston-mahjong-club-discount-code | indexing task | OK | Dec 18 12:40pm real edit (curiosity test, old sentence restored); date untouched; last crawl before: Dec 7 3:23:27pm. Slots 6 of 11 before click. |
| 2026-12-19 13:00 | /bird-and-bamboo-discount-code | indexing task | OK | Dec 18 12:40pm real edit (curiosity test, sentence added); date untouched; last crawl before: Dec 16 1:43:58am. Slots 7 of 11 before click. |
| 2026-12-19 13:01 | /mahjong-discount-codes | indexing task | OK | Dec 18 3:10am real edit (stale Updated line + SEO-description date sentence removed; no-date hub); last crawl before: Dec 13 10:39:27pm. Slots 8 of 11 before click. |
| 2026-12-19 13:03 | /tortoise-mahjong-tile-matches | indexing task | ERROR | Google showed 'Oops! Something went wrong - problem submitting your indexing request, try again later' (generic error, NOT the quota-exceeded message; request did not register); slots check said 9 of 11 in use before click, ledger count matches 9 today, so not a quota contradiction. Dec 18 12:25pm real edit pending; last crawl: Dec 18 12:12:31pm. Will retry once after a pause. |
| 2026-12-19 13:06 | /tortoise-mahjong-tile-matches | indexing task | ERROR | Retry after ~3 min pause: SAME 'Oops! Something went wrong' error, request did not register. Slots script says 9 of 11 and the ledger explains all 9 (all today 12:53-1:02pm ET, nothing older than 24h), yet Google will not take a 10th: UNEXPLAINED refusal (a request outside this ledger, e.g. from Tiffany's own clicks or Google's real limit being lower than 11). Stopped requesting per run step 1f. Tortoise + Solara + the album pages remain waiting. |
| 2026-12-20 00:12 | /oh-my-mahjong-discount-code | Main | READ ONLY | no request (her 12:11am question); last crawl Dec 19, 2026, 12:52:54 PM, Googlebot smartphone, fetch successful, indexed, canonical = the page. That is the same minute as the Dec 19 12:53 request after the Juniper + Lotus Cove edit; crawled copy not opened, so whether it holds the Dec 19 edit is not confirmed. |
| 2026-12-20 23:08 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 20 ~9:10pm real edit (album count 43, Oasis + Goat tiles, all dates December 20, 2026); last crawl before: Dec 19 12:52:54pm. Slots 0 of 11 before click. Sitting started 11:06pm ET. |
| 2026-12-20 23:09~ | /oasis-mahjong-tile-matches | indexing task | OK | New album page (Dec 19 saved, cover swap 11:50pm), first request from this ledger; last crawl before: Dec 20 1:06:45pm. Slots 1 of 11 before click. |
| 2026-12-20 23:10~ | /tortoise-mahjong-tile-matches | indexing task | ERROR | Google 'Oops! Something went wrong - problem submitting your indexing request' (generic, request did not register); same page errored twice Dec 19 too. Slots 2 of 11 before click (the 2 accepted were OMM 11:08pm, Oasis 11:12pm), so not quota. Dec 18 12:25pm real edit pending; last crawl Dec 18 12:12:31pm. Will try other pages, then retry once. |
| 2026-12-20 23:11~ | /tortoise-mahjong-tile-matches | indexing task | OK | Retry after the 11:15pm generic error (the retry fired by a mis-aimed dismiss click, then confirmed): 'Indexing requested'. First registered request for this page today. Dec 18 12:25pm real edit; last crawl before: Dec 18 12:12:31pm. Slots 2 of 11 before click. |
| 2026-12-20 23:11~ | /solara-mahjong-tile-matches | indexing task | OK | Dec 18 album flip-through layer + OMM lookbook photo real edits; last crawl before: Dec 18 11:10:30pm. Slots 3 of 11 before click. |
| 2026-12-20 23:12 | (note) | indexing task | NOTE | Rows 23:09~ to 23:11~ above first carried guessed times (23:12-23:21) while the system clock read 23:11; corrected to the system clock, marked ~ approximate. All 5 happened between 23:08 and 23:12. |
| 2026-12-20 23:13 | /mahjong-tile-matches | indexing task | OK | Dec 19-20 real edits (Oasis tile, recents-on-top + Sort row, Newest first sort, cover swap); last crawl before: Dec 14 3:53:35pm. Slots 4 of 11 before click. |
| 2026-12-20 23:14 | /beaumont-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer + Dec 20 cover swap by back-colour rule (real edits); last crawl before: Dec 11 1:14:46pm. Slots 5 of 11 before click. |
| 2026-12-20 23:15 | /year-of-the-goat-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer + Dec 20 cover swap (real edits); last crawl before: Dec 14 3:54:18pm. Slots 6 of 11 before click. |
| 2026-12-20 23:17 | /sadie-jane-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer + Dec 20 cover swap (real edits); last crawl before: Dec 12 1:57:46pm. Slots 7 of 11 before click. |
| 2026-12-20 23:18 | /pink-mahjong-tile-matches | indexing task | OK | Dec 20 cover swap by back-colour rule (image only); last crawl before: Dec 7 3:32:45pm. Slots 8 of 11 before click. |
| 2026-12-20 23:19 | /brown-mahjong-tile-matches | indexing task | OK | Dec 20 cover swap by back-colour rule (image only); last crawl before: Nov 26 7:08:54am. Slots 9 of 11 before click. |
| 2026-12-20 23:20 | /juniper-mahjong-tile-matches | indexing task | OK | Dec 18 launch pill + dates removed, flip-through layer (real edits); last crawl before: Dec 17 1:34:45am. Slots 10 of 11 before click. |
| 2026-12-20 23:22 | /deco-lagoon-mahjong-tile-matches | indexing task | ERROR | Google 'Oops! Something went wrong - problem submitting your indexing request' (generic, request did not register) on the 11th request; slots check said 10 of 11 and the ledger explains all 10 (all 11:08-11:20pm ET today). Same pattern as Dec 19 (9 accepted, then generic error): Google's effective ceiling looks like ~10 accepted, not 11. Not retried (step 1f: stop). Dec 18 colour-card repin + flip-through layer pending; last crawl Dec 13 10:02:19am. |
| 2026-12-21 15:49 | (note) | indexing task | NOTE | Mon Dec 21 sitting: slots 11 of 11 in use (all Dec 20 11:08-11:20pm), next frees 11:09pm ET. No request possible, none made. OMM (LoveShackFancy removal) first in line. Short day logged to HQ vip. |
| 2026-12-21 23:55 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 21 ~5:10pm real edit (New or restocked section moved to bottom after FAQ, dates December 21, 2026) + Dec 20 LoveShackFancy removal; last crawl before: Dec 20 11:07:51pm. Slots 0 of 11 before click. Sitting started 11:51pm ET. |
| 2026-12-21 23:55 | /deco-mulberry-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer real edit; last crawl before: Dec 16 5:54:41pm. 2 of 11 used in this sitting (OMM 11:52pm + this). Note: slots script printed 0 of 11 at 11:54pm because the OMM row is stamped 23:55, a minute after the real click (~11:52pm). |
| 2026-12-21 23:55 | (note) | indexing task | READ ONLY | Last-crawl reads, no request needed (Google crawled AFTER the Dec 18 edit): /deco-lagoon-mahjong-tile-matches Dec 21 1:00:43am; /deco-indigo-mahjong-tile-matches Dec 21 6:39:11pm; /brownstone-bloom-mahjong-tile-matches Dec 20 1:38:47pm. |
| 2026-12-21 23:59 | /shangri-la-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer real edit; last crawl before: Dec 16 7:24:08am. 3 used this sitting (OMM, deco-mulberry, this). |
| 2026-12-21 23:59 | (note) | indexing task | READ ONLY | Crawled AFTER the Dec 18 edit, no request needed: sunday-tile-set Dec 18 11:16pm; papaya-spritz Dec 21 5:55pm; spring-love Dec 20 7:20pm; preppy-soiree Dec 21 6:32pm; coquette Dec 21 1:12pm; osler Dec 21 12:30pm; talulah Dec 21 12:24pm; seabreeze Dec 21 7:35am; smith Dec 20 3:37pm. |
| 2026-12-22 00:03 | /heritage-2-0-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer real edit; last crawl before: Dec 16 5:41:13pm. 4 used this sitting (counting from 11:52pm Dec 21). |
| 2026-12-22 00:06 | /sunset-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer real edit; last crawl before: Dec 14 10:32:30am. 5 used this sitting. |
| 2026-12-22 00:08 | /jasmine-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer + OMM lookbook photo real edits; last crawl before: Dec 17 9:30:46am. 6 used this sitting. |
| 2026-12-22 00:11 | /nantucket-mahjong-tile-matches | indexing task | OK | Dec 18 flip-through layer real edit (~8:30am); last crawl before: Dec 18 8:24:40am (borderline, requested to be safe). 7 used this sitting (11:52pm Dec 21 to 12:11am Dec 22): OMM, deco-mulberry, shangri-la, heritage-2-0, sunset, jasmine, nantucket. Stopped at 7 on purpose: weekly re-date saves for 8 brands would need 8 requests, over the 9-in-use cap with the 2-slot reserve. |
| 2026-12-22 00:11 | (note) | indexing task | READ ONLY | Crawled AFTER the Dec 18 edit, no request needed: pippa Dec 20; gatsby Dec 21; limoncello Dec 18 1:59pm; luminaire Dec 20; dandy Dec 20; emerald Dec 21; willow Dec 20 5:37pm; taylor Dec 18 10:53pm; sorbet Dec 21; la-fete Dec 21; gemma Dec 21; lola Dec 21; sierra Dec 19; birdie Dec 21; moonlight Dec 20; glow-wild Dec 19 9:41pm; heritage Dec 21; palm-royale Dec 20; drake Dec 21; pearlescent Dec 18 12:16pm; amara Dec 21; lagoon Dec 21; malachite Dec 21; jade Dec 18 11:43pm; glitterville Dec 20. Every Dec 18 album-layer page on the waiting list is now either requested or crawled since its edit. |
| 2026-12-22 18:06 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 22 ~11:58am RESTORE to exact Dec 18 page (+LSF), dates December 22, 2026; last crawl before: Dec 21 11:53:08pm. Slots 7 of 11 before click. |
| 2026-12-22 18:07 | /bloomjong-discount-code | indexing task | OK | NEW page (never requested); last crawl before: never (URL unknown to Google). Slots 8 of 11 before click. Sitting stopped at 9 in use (2-slot reserve). |
| 2026-12-22 18:07 | (note) | indexing task | NOTE | Tue Dec 22 6pm sitting: 2 requested (OMM restore, Bloomjong). Stopped at 9 in use per reserve rule. Still waiting: /mahjong-discount-codes (Bloomjong row), 8 album pages (Oasis first), weekly re-date pages. Next slots free 11:56pm ET. Code-page standard check: 17 not at standard (CHECK NOTE: 'NOT READ' = live reads hit HTTP 429 from cloud IP; not a real failure). |
| 2026-12-22 18:41 | /oh-my-mahjong-discount-code | Main | NOTE | The 6:06pm request is the 2nd inside 24h (previous: Dec 21 11:55pm, 18h 11m earlier). Tiffany: Google often does not re-read right away in that case. Last crawl still Dec 21 11:53:08pm at 6:38pm. |
| 2026-12-23 11:28 | /oh-my-mahjong-discount-code | Main | READ ONLY | no request; last crawl Dec 22, 2026, 6:48:50 PM (Googlebot smartphone, fetch successful) = 42 min after the 6:06pm request, the 2nd inside 24h. Google has now read the restored Dec 18 page. |
| 2026-12-24 02:34 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 24 1:36-1:40am real edit (restore to the page Google held Dec 7 to Dec 14, dates December 24, 2026); last crawl before: Dec 22 6:48:50pm. Last request for this page Dec 22 6:06pm (more than 24h, clean first request). Slots 0 of 11 before click. |
| 2026-12-24 02:35 | /mahjong-discount-codes | indexing task | OK | Dec 22 real edit (Bloomjong glance row + visible section); last crawl before: Dec 19 1:01:48pm. Slots 1 of 11 before click. |
| 2026-12-24 02:36 | /oasis-mahjong-tile-matches | indexing task | OK | Dec 22 dating-profile slider v2 layer + 11-card profile section (real edit); last crawl before: Dec 20 11:09:05pm. Slots 2 of 11 before click. |
| 2026-12-24 02:37 | /year-of-the-goat-mahjong-tile-matches | indexing task | OK | Dec 22 dating-profile slider v2 layer (real edit); last crawl before: Dec 20 11:15:29pm. Slots 3 of 11 before click. |
| 2026-12-24 02:39 | /sadie-jane-mahjong-tile-matches | indexing task | OK | Dec 22 dating-profile slider v2 layer (real edit); last crawl before: Dec 20 11:16:32pm. Slots 4 of 11 before click. |
| 2026-12-24 02:39 | (note) | indexing task | READ ONLY | Crawled AFTER the Dec 22 edit, no request needed: beaumont Dec 23 1:48:48pm; juniper Dec 23 4:31:24pm. |
| 2026-12-24 02:40 | /deco-indigo-mahjong-tile-matches | indexing task | OK | Dec 22 dating-profile slider v2 layer (real edit); last crawl before: Dec 21 6:39:11pm. Slots 5 of 11 before click. |
| 2026-12-24 02:41 | /deco-lagoon-mahjong-tile-matches | indexing task | OK | Dec 22 dating-profile slider v2 layer (real edit); last crawl before: Dec 21 1:00:43am. Slots 6 of 11 before click. |
| 2026-12-24 02:42 | /deco-mulberry-mahjong-tile-matches | indexing task | OK | Dec 22 dating-profile slider v2 layer (real edit); last crawl before: Dec 21 11:55:24pm. Slots 7 of 11 before click. |
| 2026-12-24 02:42 | (note) | indexing task | NOTE | Thu Dec 24 2:31-2:42am ET sitting: 8 requested, 0 refused (OMM first, /mahjong-discount-codes, oasis, year-of-the-goat, sadie-jane, deco-indigo, deco-lagoon, deco-mulberry). 8 in use, stopped under the 9 cap (2-slot reserve kept). Beaumont + juniper crawled after their edits, no request needed. Code-page standard check 47/47, never_indexed 0 alarms. Waiting list now empty of unrequested saves. Next slots free Fri Dec 25 2:35am ET; next sitting Mon Dec 28 3:47pm ET. |
| 2026-12-24 03:24 | /oh-my-mahjong-discount-code | Main | READ ONLY | no request; last crawl Dec 24, 2026, 2:45:21 AM (Googlebot smartphone) = 11 min after the 2:34am request. Google has read the put-back pre-Dec-7 page. |
| 2026-12-24 16:07 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 24 1:35-1:50pm real edit ('latest arrivals' opening sentence removed, dates December 24, 2026); Tiffany's yes 1:27pm. 2nd request inside 24h, last was Dec 24 2:34am (clean ~13.5h earlier); Google may not re-read it right away. Last crawl before: Dec 24 2:45:21am. Slots 8 of 11 before click; takes the 9th. |
| 2026-12-24 16:09 | / | indexing task | OK | Dec 24 1:35-1:50pm real edit (new title, site description, 'Hi, I'm Tiffany, a certified Oh My Mahjong instructor' line, Person + credential data); Tiffany's yes 1:27pm; home carries no date by design. Last crawl before: Dec 18 1:04:58pm. Slots 9 of 11 before click, used --urgent (her word covers it); takes the 10th, 1 stays in reserve. Sitting stopped here per the waiting-list line: nothing else from the list today. |
| 2026-12-24 19:43 | /oh-my-mahjong-discount-code | Main | READ ONLY | no request; last crawl Dec 24, 2026, 4:06:47 PM (Googlebot smartphone) = read as the 4:07pm request was accepted (2nd inside 24h, read at once). |
| 2026-12-24 19:44 | / (home) | Main | READ ONLY | no request; last crawl Dec 24, 2026, 4:08:35 PM = Google has the new title, description, 'Hi, I'm Tiffany' line and Person data (previous crawl Dec 18 1:04:58am). |
| 2026-12-27 10:59 | (note) | Main | NOTE | sitemap resubmitted 10:59 (Search Console: Submitted Dec 27, 2026, Last read Dec 27, 2026, Success, 147 pages). OMM page saved 10:55-10:57am (apply-dec27.html @1b676e1b, all nine dates December 27, SEO description Dec 27), live check signed out 10:58am PASS. No request by Main: the indexing task makes it. |
| 2026-12-27 11:03 | /oh-my-mahjong-discount-code | indexing task | OK | Dec 27 real edit (saved 10:55-10:57am, nine dates December 27, 2026; sitemap resubmitted 10:59am by Main); Tiffany's yes 10:51am. Clean first request (last was Dec 24 4:07pm). Last crawl before: Dec 26 7:37:47am. Slots 0 of 11 before click. Sitting stopped here per the waiting-list line: nothing else from the list today. |
| 2026-12-27 11:03 | (note) | indexing task | NOTE | Sun Dec 27 sitting: 1 requested, 0 refused. Standard check 25/47 at the standard (22 not, 'NOT READ' from live-site 429s); never_indexed 0 alarms; sitemap_date_check 0 off, 6 NOT READ (429s, not a pass). Waiting list now empty of unrequested saves. Next sitting Mon Dec 28 3:47pm ET. |
