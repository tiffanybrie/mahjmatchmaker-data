# Indexing sitting: the run steps (owner: the "Code pages + indexing" scheduled task; Main keeps this file)
The task's prompt only says "follow this file". Change the job HERE, never in the task prompt (a prompt edit needs Tiffany's Mac approval; she must not be part of this job).
Her rules (Dec 7 2026): one submitter; a brain, no holes; a refusal means too early; nothing asked of her mid-run; HQ is the record.

## 0. Before anything
- Run `python3 scripts/checks/indexing_slots.py`. It reads docs/google/INDEXING-LEDGER.md and prints slots in use (limit about 11 per ROLLING 24 hours) and the minute the next one frees.
- Run `python3 scripts/checks/code_page_standard_check.py`. WORK LIST = new pages waiting for a first request (ledger note "saved, not requested", /faq first if still waiting), then failing code pages: old month or no verified line, top money brands first (OMM, Bam Bird, Miss Mahjong, My Fair, Anders Ruff, Mini Mahjer, Peace Love, Hip Hip, Mahj Mood, Virora), then the rest. On Mondays outside the month roll: the top money brands' weekly re-date (scripts/checks/weekly_redate_check.py).
- Run `python3 scripts/checks/never_indexed_check.py` (Tiffany Dec 14: a live brand page never sent to Google must be an alarm). Every page it names goes FIRST on the work list, ahead of everything but OMM; if any stays unrequested at the end of the sitting, that is a short day (step 4).
- Nothing on the work list: write one HQ log line "Indexing: nothing due" and stop.
- PLAN = the first N pages, N = free slots now plus slots that free within the next 90 minutes. Never save a page you cannot request in this sitting.
- Chrome: tabs_context first; one tab; Search Console must show the mahjmatchmaker property (on Dec 7 it opened as another Google account: switch account in the avatar menu; never type a password). If it cannot be reached, go to step 5.

## 1. Each page, in order
a. ONE DATE SPELLING (Tiffany Dec 7 6:31pm: uniform): the long form, e.g. "December 8, 2026", in the visible line, the FAQ answer, the FAQ data and the SEO description. Call `__swap(brand, offer, iso, long, long)`: pass the LONG form as BOTH date arguments (the 5th argument used to be "Dec 8, 2026"; not any more). Never make a save only to change spelling: a page already in the current month keeps what it has until its next normal re-date.
b0. Squarespace: both saves back to back (code block via site/livepatch/verified-merge-dec03/swap.js, then SEO description in page settings). Rules of CLAUDE.md "ONE STANDARD" and "THE DATES". A page already in the current month keeps its date.
b. curl the live page: all five on-page date spots agree; the standard check passes for that page. If not: fix it now; do not move on with a page that disagrees with itself.
c. Slots check again. If full: WAIT (Monitor/sleep) until the printed minute. Never quit for the day on "too early".
d. URL Inspection: read "Last crawl" first, then Request indexing ONCE.
e. SAME STEP: append the ledger line (time ET to the minute, page, "indexing task", OK or REFUSED, last crawl before) and commit + push. Not in the ledger = not made.
f. REFUSED while the slots check said a slot was free = a contradiction. Stop requesting. Work it out from the ledger (a request missing from it? times marked ~ approximate?). Write what you found in the ledger note. If it cannot be explained, go to step 5 with "unexplained refusal".

## 2. Hand work
Pages swap.js cannot do (no pink box or FAQ: mahjong-co, the-mahjong-press; wren-mats and i-love-mahj were rebuilt to the standard Dec 14 and now take swap.js like every other page) and sunday-mahjong (not a partner, Tiffany Dec 14: left as it is) are NOT improvised. They stay on docs/OVERDUE.md for Main.

## 3. After the last page
- Update HQ (artifact 5f9eff6f-cb0b-483a-a292-78d3967a86ef) doc hq/indexing: prepend today's line to the `quota` text (pages, times, refused), and write the same facts wherever docs/google/INDEXING-HQ.md says (if that file exists, it wins).
- hq/now brain gets one line: "Code pages: N of M at the standard, K in <month>; requested today: <pages>; next sitting <when>".
- Close every tab you opened.

## 4. Short day
If pages on the work list are still waiting when you stop, that is a FAIL: add ONE item to hq/now `vip`: "Indexing ended short: <N> pages waiting because <exact reason>", and one line in docs/audits/system-failures-<date>.md. Never log a short day as normal.

## 5. Cannot run (Chrome, laptop, Search Console account, unexplained refusal)
Do every step that needs no browser. Put ONE item on hq/now `vip` saying exactly what is blocked, send one push, and stop. Do not ask her to do anything else.

## Never
Test a discount code. Type a password. Solve a CAPTCHA. Make a second request for a page the same day. Edit a page on docs/OVERDUE.md "hand work". Request indexing from any other task or chat.

## RESERVE SLOT, ALWAYS (Tiffany Mon Dec 21 2026 1:55pm: "as a rule, I need you to always leave a check open for us. You can't run the checks to just be gone. Like when we need to make an adjustment, we need to be able to make an adjustment")
- No sitting, task or chat ever uses the LAST TWO of the ~11 requests in any rolling 24 hours for routine work. A sitting stops at 9 in use. (Raised from one to two Dec 21 4:36pm, Tiffany "tell me how this will never happen again": after an urgent fix uses one, one is still open.)
- ORDER: the Oh My Mahjong code page is always the FIRST request of a sitting when it is on the waiting list. A sitting never spends more than 9 in one go.
- The reserve is only for an urgent adjustment: a fix Tiffany asks for, or the Oh My Mahjong code page when it has not been requested that ET day (her 8:07am: "you didn't hold back a slot for Oh My Mahjong"). Use `--urgent` only then.
- Run `python3 scripts/checks/indexing_slots.py --page <url>` before EVERY request; exit 2 = RESERVE SLOT: stop, the rest waits.
- No sitting is fired while an Oh My Mahjong page edit waits on her answer: finish the edit first. (Dec 20: the 11:05pm sitting used all 11; her 11:06pm 'c take it out' then waited ~24h.)

## Waiting list (new pages saved, not yet requested)
- WAITING, REQUEST FIRST at 11:09pm Mon Dec 21 (Main, ~4:50pm ET, her Chrome; Tiffany 4:40-4:41pm "moved that section all the way to the bottom" / "put the live editable area ... at the bottom. We don't need to do any more than that"): https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code "New or restocked" section MOVED, word for word, from under the code line to after the FAQ (above More brands I love). Nothing else changed: same length (72,008), dates December 20, 2026, live block = intended source byte for byte, JSON-LD parses, standard 46/46. Includes the Dec 20 11:35pm LoveShackFancy removal. FUTURE REFRESHES edit ONLY this bottom section; nothing above it moves or grows (one item in, one out).
- WAITING, REQUEST FIRST on Mon Dec 21 (Main, Sun Dec 20 2026 ~11:35pm ET, her Chrome, Tiffany 11:06pm "c take it out"): https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code REAL EDIT saved AFTER tonight's 11:08pm request: the LoveShackFancy note removed (the only LoveShackFancy mention on the page). Dates stay December 20, 2026 x7 (curl-checked: 0 LoveShack, 7 dates, 43 album tiles). Today's request for this page is used, so it goes in at the Mon Dec 21 sitting.
- WAITING, REQUEST FIRST (Main, Sun Dec 20 2026 ~9:10pm ET, her Chrome, Tiffany 8:46pm "we should refresh the OMM page"): https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code REAL EDIT saved (the Mon Dec 21 refresh she approved 12:38am, moved up): album count 41 -> 43 (x3 visible + FAQ schema), Oasis + Year of the Goat tiles added to the album grid (43 tiles), Oasis "(see the matches)" in New or restocked, flowers-as-dots sentence now four incl. Year of the Goat, Beaumont + Sadie Jane grid covers @8099728b, JSON-LD WebPage name = page title, every date December 20, 2026 (x7 live) / 2026-12-20 (x2), 0 old dates; curl-checked live. LoveShackFancy note and holiday line kept (LSF wording waits on her answer). Today's OMM slot unused (last request Dec 19 12:53pm).
- WAITING (Main, Sat Dec 19 2026 9:34pm ET, her Chrome): NEW PAGE https://www.mahjmatchmaker.com/oasis-mahjong-tile-matches (Oasis album, quiet launch; 48 matches; block @d0a72268). Saved and live-checked, NOT requested. Re-saved 11:50pm (cover swap only). /mahjong-tile-matches: Oasis tile 9:50pm; recents-on-top + Sort row 11:52pm (real edits, no request needed unless she says).
- DONE Dec 19 12:53pm (requested, OK; ledger line 82; Tiffany approved the run 12:49pm): (Main, Sat Dec 19 2026 9:50am ET, her Chrome, OMM 2-day refresh): https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code REAL EDIT saved (block 9:48am, SEO description 9:50am): "New or restocked" gained Juniper tiles (with its album link) and the Lotus Cove mat, both in stock on ohmymahjong.com products.json 9:40am; LoveShackFancy note and holiday line kept; every date December 19, 2026 (x7 live) / 2026-12-19 (x2), 0 old dates, JSON-LD parses, standard check 46/46. Saved, NOT requested: Main tried to fire the indexing task with this page only at 9:52am and auto mode blocked the fire (needs Tiffany's approval click). Request it FIRST at the next sitting.
- WAITING (Main, Fri Dec 18 2026 ~6:35am ET, her Chrome): /solara-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~6:10am ET, her Chrome): /tortoise-mahjong-tile-matches. REAL EDIT saved: Bam Bird Boutique Lucite Tortoise racks linked first on the 10 cards that show them (her Dec 18 5:58am note). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~3:35am ET, her Chrome): /juniper-mahjong-tile-matches and /sadie-jane-mahjong-tile-matches. REAL EDIT saved on each: launch pill + 4 launch-date sentences removed (album pages never carry dates). Live re-read clean (scripts/checks/album_no_dates_live.py PASS, 61 pages). Saved, NOT requested: one request each when slots allow, after the code pages.
- WAITING (Main, Fri Dec 18 2026 ~3:10am ET, her Chrome): https://www.mahjmatchmaker.com/mahjong-discount-codes (the codes list page). REAL EDIT saved: the stale 'Updated November 19, 2026.' line and the 'Updated December 2, 2026.' SEO-description sentence removed (her Dec 4 yes; this page carries NO date, gate scripts/checks/hub_no_dates.py). curl-checked live. Saved, NOT requested: one request at the next sitting with a free slot. Also saved the same night, each one request when slots allow, after the code pages: /brand-watch (date lines out of the built-in copy), /mahjong-tile-matches (Rainbow Row layer), /links (new Shop My card).
- DONE Dec 17 3:44-3:55pm (requested, all 9): Tue Dec 15 2026 2:35pm ET (Main, weekly re-date of the top money brands, her Chrome): REAL EDITS saved on 9 pages: https://www.mahjmatchmaker.com/bam-bird-boutique-discount-code , /miss-mahjong-discount-code , /my-fair-mahjong-discount-code , /anders-ruff-discount-code , /mini-mahjer-discount-code , /peace-love-mahjong-discount-code , /hip-hip-mahjong-discount-code , /mahj-mood-discount-code , /virora-mahjong-discount-code . Each: new "New or restocked at <Brand>" section (current in-stock or pre-order items, brand ref links, no dates), every date December 15, 2026 / 2026-12-15 incl. SEO description (short form gone), curl-checked live (0 old dates), code_page_standard_check 46/46. Saved, NOT requested: one request each at the next sitting (the task, not a chat), after the waiting pages above.
- DONE Dec 15 1:07am (requested): Mon Dec 14 2026 ~8:10pm ET (Main, Tiffany 6:03pm OMM ranking drop): https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code REAL EDIT saved: Year of the Goat added (tile sets are included in the code, Tiffany Dec 6 11:40pm) to "New or restocked", lead line now "Use Oh My Mahjong discount code MAHJMATCH for 10% off regular-priced items", all 7 date places December 14, 2026 / 2026-12-14 incl. SEO description and FAQ (short form gone), curl-checked, standard check 46/46. TOP PRIORITY request at the next sitting, ahead of everything else. Google's last crawl was Dec 7.
- Mon Dec 14 2026 6:05pm ET (Main, never_indexed_check.py first run): no request since Dec 3 on https://www.mahjmatchmaker.com/maison-mahj-discount-code (last Nov 16) and https://www.mahjmatchmaker.com/the-mahjong-press-discount-code (last Nov 13); Miss Mahjong (last Nov 19) goes in with the Tue Dec 15 weekly re-date. Request each at the next sitting.
- Mon Dec 14 2026 5:55pm ET (Main, from Tiffany's Google-tab question): https://www.mahjmatchmaker.com/averill-mahjong-discount-code has NEVER had a request (live, verified December 10, 2026). First request at the next sitting.
- Mon Dec 14 2026 ~10:05am ET (Main, Tiffany 9:21am "should be corrected"): https://www.mahjmatchmaker.com/wren-mats-discount-code and https://www.mahjmatchmaker.com/i-love-mahj-discount-code rebuilt to the one standard (pink box, FAQ, FAQPage schema dateModified 2026-12-14, SEO description), verified December 14, 2026, curl-checked, standard check PASS. Saved, NOT requested: one request each at the next sitting (the task, not a chat).
- Dec 11 2026 ~7:55pm ET (Goat launch lane): https://www.mahjmatchmaker.com/year-of-the-goat-mahjong-tile-matches (new album page, first request; do NOT click from a chat). Also on the list: /mahjong-tile-matches (edited: Goat card added first + Purple grid) and /links (not needed).

## Every sitting (added Dec 9 by Main)
- Read the Oh My Mahjong page's last crawl in URL Inspection (read only) and write it as a READ ONLY ledger line, even on a day with nothing to save. Dec 9 Main reading: last crawl still Dec 7 4:52pm, before the Dec 7 5:10pm save.

## Dec 8 notes for the next sitting (Main)
- swap.js now takes a 7th argument, the page's own code, for a page whose code is not plain MAHJMATCH: `__swap(brand, offer, iso, long, long, plain, code)`. Yellow Mountain was done with 'MAHJMATCH10-YMI-2025'. It also removes an old trailing "Verified <date>." sentence from the FAQ answer, so one answer never carries two dates.
- STILL WAITING, do these first on Dec 9: Noli June `__swap('Noli June','10% off Noli June&rsquo;s eligible collections on orders of $100 or more', iso, long, long)`; Mah Jongg Maven `__swap('Mah Jongg Maven','5% off (not valid on NMJL cards or custom Jokers)', iso, long, long)`. Dry run of both against the live pages was clean (tmpl 1 faqver 2 dm 2 topfirst 1). A brand written with an HTML entity in the page (Soir&eacute;e) is passed that way as `brand`, with the plain spelling as `plain`.
- SEO description pattern used Dec 8: "<Brand> discount code: <CODE> for <offer>, verified <Month D, YYYY>. <what they sell>, plus my favorites."
- If Squarespace will not enter edit mode (toolbar shows a black square, no Save/Exit, after 60 seconds): do not keep clicking. Close the tab, open a new one, try once more; if it still hangs, stop, save nothing, and log the pages as waiting.
- Before touching Chrome: `python3 scripts/checks/indexing_slots.py` prints SUBMITTER. If that is not you, stop.
- DONE Dec 17 3:44pm (requested): Thu Dec 17 2026 3:41pm ET (Main, Tiffany 3:36pm "make this change right now"): https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code REAL EDIT saved (block 3:39pm, SEO description 3:41pm): "New or restocked" gained Emerald + Sorbet tiles, Birdie Green + Imperial mats (in stock on products.json 3:36pm), Starling removed (sold out); added "Last-minute holiday shopping?" line and the LoveShackFancy note; every date December 17, 2026 (x7 live) / 2026-12-17 (x2), 0 old dates, JSON-LD parses. Indexing task fired 3:42pm with this page first, then the 9 pages saved Dec 15.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /juniper-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /sadie-jane-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /deco-lagoon-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /deco-indigo-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /deco-mulberry-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /beaumont-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:10am ET, her Chrome): /year-of-the-goat-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /brownstone-bloom-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /sunday-tile-set-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /papaya-spritz-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /spring-love-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /preppy-soiree-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /lilac-soiree-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /shangri-la-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /coquette-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /osler-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /talulah-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /seabreeze-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /smith-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /pippa-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /gatsby-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /limoncello-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /luminaire-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /dandy-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /emerald-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /willow-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /heritage-2-0-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /nantucket-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /sorbet-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /sunset-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~8:30am ET, her Chrome): /taylor-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /la-fete-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /jasmine-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /gemma-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /lola-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /birdie-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /sierra-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /moonlight-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /glow-wild-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /heritage-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /palm-royale-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /drake-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /pearlescent-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /amara-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /lagoon-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /malachite-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /jade-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 ~11:30am ET, her Chrome): /glitterville-mahjong-tile-matches. REAL EDIT saved: album flip-through layout layer (@899520dd). Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 11:35am ET, her Chrome): /deco-lagoon-mahjong-tile-matches. REAL EDIT saved: colour card repinned to 8125ef12a (her mat order). Saved, NOT requested (one submission per page per day: merge with its earlier waiting line).
- WAITING (Main, Fri Dec 18 2026 12:25pm ET, her Chrome): /tortoise-mahjong-tile-matches. REAL EDIT saved: 32 cards rebuilt with Bam Bird Lucite Tortoise racks, rack captions (Hawksbill out, OMM Tortoise Shell off 13 cards), new colour card, album flip-through layer. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 1:20pm ET, her Chrome): /willow-mahjong-tile-matches. REAL EDIT saved: OMM lookbook table photo added to At The Table. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 1:20pm ET, her Chrome): /jasmine-mahjong-tile-matches. REAL EDIT saved: OMM lookbook table photo added to At The Table. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 1:20pm ET, her Chrome): /glow-wild-mahjong-tile-matches. REAL EDIT saved: OMM lookbook table photo added to At The Table. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 1:20pm ET, her Chrome): /solara-mahjong-tile-matches. REAL EDIT saved: OMM lookbook table photo added to At The Table. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 1:20pm ET, her Chrome): /moonlight-mahjong-tile-matches. REAL EDIT saved: OMM lookbook table photo added to At The Table. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 12:35pm ET, her Chrome): /mahj-mood-discount-code. REAL EDIT saved: curiosity-line test sentence (docs/tests/CURIOSITY-LINE-TEST-dec18.md); date untouched. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 12:35pm ET, her Chrome): /mac-and-miller-mahjong-discount-code. REAL EDIT saved: curiosity-line test sentence (docs/tests/CURIOSITY-LINE-TEST-dec18.md); date untouched. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 12:35pm ET, her Chrome): /charleston-mahjong-club-discount-code. REAL EDIT saved: curiosity-line test sentence (docs/tests/CURIOSITY-LINE-TEST-dec18.md); date untouched. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 12:40pm ET, her Chrome): /charleston-mahjong-club-discount-code. REAL EDIT saved: curiosity test (charleston-mahjong-club: old sentence restored); date untouched. Saved, NOT requested.
- WAITING (Main, Fri Dec 18 2026 12:40pm ET, her Chrome): /bird-and-bamboo-discount-code. REAL EDIT saved: curiosity test (bird-and-bamboo: sentence added); date untouched. Saved, NOT requested.
- WAITING (Main, Sat Dec 19 2026 12:30am ET, her Chrome): /mah-jongg-maven-discount-code. REAL EDIT saved: one FAQ line with the real discount (visible FAQ + FAQ data), her yes Dec 19 12:21am; dates untouched. Saved, NOT requested.
- WAITING (Main, Sat Dec 19 2026 12:30am ET, her Chrome): /splash-of-color-discount-code. REAL EDIT saved: one FAQ line with the real discount (visible FAQ + FAQ data), her yes Dec 19 12:21am; dates untouched. Saved, NOT requested.
- WAITING (Main, Sat Dec 19 2026 9:05am ET, her Chrome): /maison-mahj-discount-code. REAL EDIT saved: Dark Wood Racks card now shows the dark wood racks photo (was the ombre acrylic racks photo); featured tile set card changed from House Line No. 1 to Empire State of Mahj, her favourite (her words 8:46am). Title, dates, verified line, FAQ untouched. Saved, NOT requested.

- WAITING (added by Main Dec 20 12:08AM ET): https://www.mahjmatchmaker.com/mahjong-tile-matches (Newest first sort added Dec 20; saved code block)
- WAITING (Main 2026-12-20 12:38AM): https://www.mahjmatchmaker.com/mahjong-tile-matches cover swap by her back-colour rule (image only)
- WAITING (Main 2026-12-20 12:38AM): https://www.mahjmatchmaker.com/beaumont-mahjong-tile-matches cover swap by her back-colour rule (image only)
- WAITING (Main 2026-12-20 12:38AM): https://www.mahjmatchmaker.com/year-of-the-goat-mahjong-tile-matches cover swap by her back-colour rule (image only)
- WAITING (Main 2026-12-20 12:38AM): https://www.mahjmatchmaker.com/sadie-jane-mahjong-tile-matches cover swap by her back-colour rule (image only)
- WAITING (Main 2026-12-20 12:38AM): https://www.mahjmatchmaker.com/pink-mahjong-tile-matches cover swap by her back-colour rule (image only)
- WAITING (Main 2026-12-20 12:38AM): https://www.mahjmatchmaker.com/brown-mahjong-tile-matches cover swap by her back-colour rule (image only)
