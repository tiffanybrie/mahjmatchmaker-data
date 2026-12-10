
- 12:40am (rebuild session): Bam! Let's Mahjong #4641 (Dec 3 4:51pm, $85.50 sale, $8.55) was never in HQ money, not even as '?'. Found from her Bam! Let's commission-page screenshot. Cause: Bam! Let's is on its own UpPromote portal (not the Marketplace, not GoAffPro), which sweeps may not open, so its only signal is the referral-order email; no Dec 3 order email exists in mahjmatchmaker@ (connector search), and the Dec 3 checks logged nothing from tiffanybrie@ for it. Fixed: money/2026-12-03 +$8.55 (46 orders, $1,076.19); money/2026-12-09 #4671 $36.00 filled, day closed ($1,042.99). Open: brands with no dashboard we can read (Bam! Let's, and any other own-portal brand) can lose an order silently when the email is missed; proposed check: each Monday compare each own-portal brand's order count in HQ with the referral emails in both inboxes and list gaps on HQ.

## Year of the Goat round 2 never reached her HQ Albums tab (found by Tiffany 10:53am)
- Fixed: Main added the rows[] by hand (hq/albums v120); rebuild added the items[] entry for Goat (review-sent, round 2), moved Oasis to round 2 (v121).
- Why it got through: the review-page send step (build_review.py printout, NEW-ALBUM-CHECKLIST, Playbook) wrote hq/now only; nothing required hq/albums, and no check compared a review send with HQ Albums. Records also kept round-2 sends only in a status sentence (Goat), so nothing could read them.
- Mechanical fix: scripts/albumreview/hq_albums.py (plan / mark / snapshot / check) + album_gate [10g] "review page not on HQ Albums" (single set and --in-progress, so the front door shows it); FAILs on a status saying a round was sent with no review.round<N>_sent. build_review.py and read_review.py print the step. Ledger column review_on_hq_albums; rebuild sweep refreshes the HQ Albums snapshot and runs the check.

## Year of the Goat review page said "Tiles ready in Find Your Mat-ch" while the live app had no Goat set (found by Tiffany 11:38am)
- Why it got through: album_gate [1] and build_review step 1 set DONE from config/album-fym-sets.json (a slug) + config/tableview-back-colors.json (walls). Both were written Dec 9 23:11 as prep; the record's owed[0] said the FYM load was still to do, but the review page never shows owed. Nothing read the live build.
- Mechanical fix (bbeeef06): scripts/checks/fym_live_check.py + album_gate [1L]: the album's FYM set and every record fym_mats key must be in the build site-app/live.json names (read via git; cannot read = FAIL, never pass). Main's fym_live.py drives review step 1 (ticks only when live); it now falls back to git when jsDelivr is blocked. build_review prints [1L] as a NOTE so a review page can still be built, with step 1 not done.
- Ran across every album (24 colour-card sets vs live 1.25.17): Year of the Goat is the only false one.
- Fix for Goat itself: FYM 1.25.18 (Goat tile set + Goat mat), building now; [1L] turns PASS only when live.json points at it.

## Sweep 1:23pm: album_gate [10g] false alarm on Year of the Goat round 3
- HQ Albums had Goat at round 3 with stage 'launch-ready' (Main: album final, round 3 = social OK); [10g] only accepted stage 'review-sent' and the snapshot dropped every other item.
- Fixed: any open stage counts (closed = live/archived/cancelled/done/launched); snapshot keeps every item with a link. Tested: PASS on real data, FAIL when the Goat item is set to 'live'.
- CLOSED 2:12pm: FYM 1.25.18 live (Goat set + Goat mat), independent QA 2 rounds. [1L] PASS for all 24 album sets. Second miss found while closing: fym_live_check read a stale local copy of live.json (said 1.25.17 after the move); fixed: it fetches the pointer every run and says so when the fetch fails.

## Twin mats called "her decision" though she had settled it (Tiffany ~2:25pm: "That decision was already settled")
- The 1.25.18 scrub left 30 neoprene/leatherette twin pairs as two FYM listings with one name, and the rebuild reported it as a decision for her. Her rule was in ANSWERS (Nov 8: twins are one card; Dec 8: "= ONE card"); nobody searched ANSWERS before calling it open.
- Fix: FYM 1.25.19 merges each pair to one card (her album picks keep their own twin); new gate check FAILs when two visible mats of one brand share a name. Rule kept: before writing "open item / her call", grep docs/ANSWERS.md + HER-ASKS for the topic.
