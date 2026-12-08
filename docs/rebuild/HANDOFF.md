# Rebuild hand-off (read this first in a fresh session)

Owner: the rebuild session. Branch: `rebuild` (never merge before switch-over). Tiffany approved the Dec 3 "Bible" plan; read docs/rebuild/PLAN.md for the 9 steps and the branch rules, STATUS.md for progress.

## Where things stand (Dec 6)
- Step 1 (sort OVERDUE) first pass done: docs/rebuild/overdue-sort.json and overdue-sort.md. Next: check the 51 done/stale and 44 waiting-on-Tiffany lines against docs/ANSWERS.md and the record (about 8 of the waiting ones are one action: re-approving task prompts; several look already settled).
- Then step 2: album and content ledger, Beaumont as row 1, launch gate reads it.
- Her rule: 24 hours replaces every 48 hours in the plan; a daily drain of the oldest doable items is added.
- Do not load CLAUDE.md (frozen by Main until switch-over).

## Facts to carry
- Models: this rebuild runs on Sonnet 5.5. Duet's tasks run on Opus and cannot be changed from here; Duet Heartbeat and Morning brief are off.
- Main and the watchdog sit in the "Emery & Oak" project, not Mahj Matchmaker. Fix at switch-over.
- Watchdog step 8 says 48h and needs 24h. Duet's Google checks should move to Sonnet at switch-over.
- Public repo holds payout data. Sales-check prompt says 2 light runs but cron runs 7.
- Open question for Tiffany: Beaumont pins say 66 matches, caption and group post say 67.
- Rules: new files only, no Squarespace/Gmail/dashboard/task-prompt edits, one STATUS line a day, ten-question test before switch-over.

## Dec 7 change: signed-out Google checks move from Duet to Main
- Main found a way to run the signed-out code checks through the signed-out Claude desktop app. Tiffany is telling Duet to stop the Google AI Overview check (trig_01VGmq3LaQg3tesetwWZCvvb).
- Duet is NOT deleted. At switch-over, Duet's remaining jobs get decided; the Google AI Overview check is no longer one of them.
- Dependency to fix (Main's job, a task-prompt edit): Duet's "Google codes watchdog" Part B reads HQ aioCloud/<today> (index, -b1..b4, -q docs) and reports a miss when there are no counted rows. If Main writes results somewhere else or in another shape, that watchdog will report a miss every 3:20pm run. Either Main keeps writing the same aioCloud docs and fields, or the watchdog's Part B is repointed.
- Keep the rule: a blocked or unread check is "not checked", never a zero.
- Rebuild ledgers (steps 2-4) should list the Google check owner as Main, not Duet.

## Dec 7: Duet decision rule (Tiffany)
Tiffany's experience: Duet breaks down under complexity, gives wrong answers, and its model can't be controlled from here. It does well on simple single-purpose prompts. So Duet earns jobs by proof, not by default.
- Scorecard per Duet task, last 14 days: ran / finished / output correct (spot-checked by the rebuild session against the real source, never Duet's self-report). Seen so far: first sign-in answer wrong on Dec 7 (said only ShopMy; Squarespace too); Dec 5 7:20pm and 10:20pm Google runs did not fire; Google runs blocked all of Dec 6.
- Keep a job on Duet only after a month of verified clean runs. Otherwise it moves to a Sonnet cloud task in the project (Main builds it; Tiffany approves each prompt; run beside Duet's copy for 2 days first).
- Duet reports; it never decides.
- Signed-in cloud browser: Squarespace held since at least Nov 17, ShopMy for days. UpPromote and GoAffPro dropped; cause UNKNOWN (one test, Dec 5, 3h40m). Earlier laptop sign-ins dropped too (Oct 29, Oct 31, Dec 3). Money-in-cloud on Duet only started Dec 5 per the record seen; Duet's earlier money history not checked. Do not write "UpPromote ends sessions" as fact.
- Phone notifications are the one thing Duet does that project tasks are unproven at; test before retiring anything.

## Dec 7: code pages and Duet (Tiffany)
- Duet never edits or judges code pages (history: asked "do all dates agree?" repeatedly, answered yes without reading the whole page). Code-page edits stay with Main on Fable, one page at a time, with the front-door standard check as the gate.
- A model never answers a pass/fail question on its own. A script prints every value it found (all five date spots per page: visible line, FAQ, description, hidden WebPage dateModified, hidden FAQ text) and the model only relays it. TODO for the rebuild: check scripts/checks/code_page_standard_check.py and live_codes_check.py print every date, not just pass/fail; replace Duet's daily date-match check with that script output.
- Fable usage: let scripts do date-reading so Fable is spent on judgment only.
- ShopMy linking matters (keeps Find Your Mat-ch current). Old pattern: Ops chat on Sonnet using the browser, run at her prompt. Open: can a Sonnet project task hold a ShopMy sign-in and run on a schedule? Ask Main; test before retiring Duet's ShopMy sign-in.
- Cloud browser is in beta in regular Claude too, so Duet's sign-in edge may be short-lived.

## Dec 7 decisions and open items
- Tiffany Dec 7: 12 Days of Christmas DAY 9 (Wed Dec 9) = Charleston Mahjong Club Apres Ski album (slug cmc-cabana-apres-ski). Closes overdue item 264. NOTE: the album ledger shows this album's slot is Dec 7 and its page is NOT live yet, so it must be live by Dec 9 for Day 9. Owner: Main (album build/go-live).
- OPEN, code-page standard (Main/Fable decides, no edits until Tiffany approves): the live pages write the verified date in two spellings (24 of 27 pages with both: headline "December 4, 2026", FAQ "Dec 4, 2026"; 3 long in both; 19 pages no FAQ date). Tiffany remembers deciding one spelled-out month everywhere; no record of it in the repo. Recommendation: long month in every spot incl. meta description and hidden data, rolled out without any script writing to the pages. Rebuild scripts only READ pages and normalise both spellings before comparing.
- Tiffany Dec 7: she already re-opened and re-approved the Mac scheduled tasks when they were moved to Sonnet. That is NOT proof the prompt edits in overdue items 24, 134, 135, 139, 140, 184, 280, 314, 344, 348 were applied. TODO: read each task's live prompt (list_triggers) and close an item only if its required text is present (read-handoffs-first step, GoAffPro/payout steps, signed-out alert, close-tabs step, merged HQ cleanup). Do not ask her to re-approve anything until a prompt actually needs an edit.

## STANDING RULE, UpPromote (Tiffany Dec 7, "explained many times")
- UpPromote lives in the UpPromote MARKETPLACE dashboard under mahjmatchmaker@. Every brand on mahjmatchmaker@ shows up there under that one login. Read codes, orders and commissions from the Marketplace.
- NEVER open or sign in to an individual brand's UpPromote login screen (af.uppromote.com/<brand>...). It only holds one sign-in at a time and always shows signed out; signing in to one brand locks you into that brand until it is logged out. Only brands still under tiffanybrie@ use individual screens, and Claude never logs in to those; they are read from the tiffanybrie@ emails/screenshots.
- So Fait a Main (on mahjmatchmaker@): get its code from the Marketplace, no login from Tiffany. OVERDUE lines 70 and 75 that say "TIFFANY must log in to af.uppromote.com/fait-a-main-studio" are WRONG and must be rewritten at switch-over.
- Awin: Tiffany already gave an Awin login once and has lost it; find where it was stored before asking her again.
- Do not treat Marketplace drops as explained by this rule. This rule explains individual-screen drops only; the cause of Marketplace session drops is still unknown.
- Tiffany Dec 7: (a) W-9 for Bam! Let's is NOT filed or filled; it goes to the TOP of her HQ list (Main/HQ cleanup does that; the rebuild branch does not edit dashboards). Overdue item 283 stays open, $114.30 pending. (b) The /faq rewrite (overdue 315) is the GENERAL site page mahjmatchmaker.com/faq, not the per-code-page FAQs. It is NOT old: it stays open until she has SEEN the draft and approved it. Draft link: https://claude.ai/artifact/YBHPK1UkeoRMqUs8jo7tuB (Dec 3 5:36pm, 23 Q+A, Dapper removed). Always show her the link, never ask "approve the FAQ?" without it.
- Money report spec written: docs/rebuild/spec-money-report.md (orders always counted; dollars '+ ?' until known; one HQ screenshots entry that the logger closes).
- Tiffany Dec 7: /faq rewrite (overdue 315) handed back to Main for a Fable optimization pass. Item STAYS OPEN, labeled 'Post Fable optimization' in HQ; she approves only that version. Old draft link https://claude.ai/artifact/YBHPK1UkeoRMqUs8jo7tuB is superseded once Main sends the new one.
- Tiffany Dec 7 correction to the money spec: email counting is ONLY for tiffanybrie@ brands. mahjmatchmaker@ brands come from the group dashboards (UpPromote Marketplace accurate; GoAffPro may lag, needs a 7-day lag test + safety net). Spec rewritten.

## Duet review: candidates to TEST (from Main on Fable, Dec 7; none audited)
For: Squarespace signed in since ~Nov 17 and ShopMy since before Dec 5 (Duet's own claim, corrected once); Nov 23 Duet had Averill's code status right when Main had it wrong; published new brand code pages in Nov (Spools and Brewtifully then waited Nov 18-23).
Against: UpPromote/GoAffPro sign-ins drop within hours (Dec 5, ~3h40m); Google checks blocked repeatedly (moved to Main); Tiffany reports yes-when-no answers and "dates correct" when they were not.
Unproven: newsletter/inbox watching (test: script lists partners with no newsletter in 30 days vs what Duet flagged); Brand Watch collecting (test vs the brands' own sites for a week).
Main's recommendation: keep Duet only as hands in the signed-in cloud browser (new brand page build in Squarespace, ShopMy linking, Mini Mahjer payout read); every result checked by a script against the live page or the record, never by Duet or another bot; Duet never edits an existing code page; each kept task passes a ten-day test first. This matches the rule already in this file.
- Old-information pass (Dec 7, at Tiffany's instruction): removed 37 settled lines from the live OVERDUE with a word-for-word archive; rewrote the Fait a Main login ask; review lists in docs/rebuild/STALE-CANDIDATES.md. Front door prints every OVERDUE line in every Main message, so fewer lines = cheaper Fable turns.
- Dec 7 7:40pm ET (session on Fable at Tiffany's switch): THIS SESSION CAN READ HQ (claude-artifacts db_get on slug 5f9eff6f-cb0b-483a-a292-78d3967a86ef, e.g. hq/now) and has db_write. It is cloud, persistent, has repo push and the task list. So it can be the always-on catcher for everything that needs no Chrome. Found on first read: Main already put the 5 sale questions on hq/now (sale-questions-dec08); hq/now still asks the Day 9 question she answered Dec 7 (and her answer cannot ship before Dec 14); hq/now 'ten' holds a homework item (make a new chat to fix the watchdog's repo access); 'task' line is stale (Planoly). Honest note: tonight's registers and gates are only useful once a run calls them; the sweep (daily run prompt, 3 times a day) is that wiring.
