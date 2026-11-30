# Scheduled task audit, Sun Nov 29 / Mon Nov 30 2026 (read only; nothing changed)

Enabled tasks: 38 (31 recurring, 7 one-shot). Recurring volume about 458 runs/week (1 recurring only monthly counted as 0.23/wk).
Context: every recurring task's last_run is Nov 24-25 (or older) except sales check, HQ messages and cloud AIO check, which fired Nov 30 03:04-03:20Z. Tasks were re-saved Nov 30 02:59-03:00Z after the Nov 25-29 pause. Times below are ET (cron "CRON_TZ=America/New_York" read directly; two UTC crons converted).
"Laptop Chrome?" = prompt needs her Chrome / tiffanybrie inbox / Squarespace, or task is bound to her MacBook. "opt" = only as fallback.
Model: "Sonnet" = claude-sonnet-5-5. "(unset)" = model field blank (not pinned to Sonnet).

| id | name | schedule (ET) | runs/wk | model | laptop Chrome? | purpose | last_run |
|---|---|---|---|---|---|---|---|
| trig_01QxDUmbDJL6vtq7jBex2pAB | Finish Tuesday group post + show Tiffany | one-shot Mon 11/30 11:20am | 1 (once) | (unset) | bound to MacBook | finish Dec 1 FB group post for her Monday review | none yet |
| trig_01HyWetojrwo1C2Dy7KjqKoD | Catch-up: FYM 1.23.3 QA + OVERDUE | one-shot Sun 11/29 11:20pm | 1 (once) | (unset) | bound to MacBook | FYM 1.23.3 plan, group-post draft check, OVERDUE | none yet |
| trig_01MjXy87esVRaB6uroG2oMEZ | Revisit: MAHJMATCH on coupon sites | one-shot Sun 12/6 11:10am | 1 (once) | (unset) | bound to MacBook | bring back coupon-site yes/no | none yet |
| trig_019BXf5kvQB7GftQYLhjePHd | Dec 1: OMM page bundle + month roll, one save | one-shot Tue 12/1 7:45am | 1 (once) | (unset) | bound to MacBook | verify month-roll task re-dates OMM page once, #worth-it survives | none yet |
| trig_01YFuDKYKFCsWRGpds2bF65G | Daily Google + money read (Main) | one-shot Mon 11/30 10:20am (chain; re-books itself daily via send_later) | 1 now | (unset) | bound to MacBook (reads UpPromote/GoAffPro/Gmail) | writes hq/now.brain daily | none yet |
| trig_01UP6tDDDx6vvDEDW6poRddP | Month roll: code page dates to December | one-shot Tue 12/1 9:00am (re-wakes daily till done) | 1 (chain) | (unset) | yes (Squarespace + Search Console) | re-date every code page, 8 pages/day, one indexing request each | none yet |
| trig_01PJe2g7j7UtmDi57EBpu31D | After Black Friday: change codes back to normal | one-shot Wed 12/2 1:17pm | 1 (once) | (unset) | no (own cloud browser; Hearth) | return BF-raised code %s to normal | none yet |
| trig_01TBdZPj3caRQCdJv3Bmpcvh | HQ messages: hourly answers on HQ | hourly 8:05am-11:05pm = 16/day | 112 | Sonnet | no | answer whatever she typed in HQ | OK 11/30 03:05Z (26s) |
| trig_016NjWW8588mtr7SFA8nuPET | Weekly SEO strategy review | Tue 8:13am | 1 | Sonnet | opt (Chrome lock text) | rank brands by earnings opportunity, strategy docs | OK 11/24 |
| trig_01Pi99BCSKAEkSfuiwqhoX2a | Monthly site maintenance | 1st of month 8:37pm (next Dec 1) | 0.23 | Sonnet | yes (built-in browser pane) | dead links, retired items, mobile layout | never fired |
| trig_01KCEzj4S4PEJue4uoxd2M2U | /links weekly refresh | Sun 6:37pm | 1 | Sonnet | opt (Squarespace paste only if off) | keep /links card current | OK 11/22 (11/29 run not shown) |
| trig_01EAHSJPWbnXYQiydCrtQg9a | Daily ShopMy pickup | daily 9:02am | 7 | Sonnet | no (cloud only) | every ShopMy mat incl. Amazon into FYM staging | OK 11/25 |
| trig_01FvEzQkxSePHUybx8hR6bcV | Monday social numbers + brand watch + new-products roundup | Mon 3:37pm | 1 | Sonnet | yes (Instagram follow/favorite in Chrome) | Planoly numbers, IG follows, reshares, new-arrivals draft | OK 11/23 |
| trig_01Pv841YHm2T6VX7Lc1tkvgY | Partner newsletter signups (until done) | daily 12:41pm | 7 | Sonnet | yes (Chrome sign-up forms) | sign mahjmatchmaker@ up to partner newsletters until no TODO rows | OK 11/25 |
| trig_01NB49EuSkvJUxV6TxT77fwe | Partner coverage owner (daily) | daily 1:47pm | 7 | Sonnet | opt (Chrome for non-Shopify stores) | whole partner stores into Find Your Mat-ch | OK 11/25 |
| trig_01XtVMqKNdDUQttmDFqpFMcL | Sales check | 12:04am, 10:04am, 2:04pm, 4:04pm, 6:04pm, 8:04pm, 10:04pm = 7/day | 49 | Sonnet | yes (UpPromote, GoAffPro, tiffanybrie inbox in Chrome) | today's money doc; 12:04am close-out | OK 11/30 03:04Z |
| trig_01SA1o33L3SrWFVfcjtMNmJg | Main hand-off reader | 7:35am, 1:35pm, 7:35pm = 3/day | 21 | Sonnet | no | read/answer HQ hand-offs to Main, red-card stuck ones | OK 11/25 |
| trig_01Ukfph5eUnfCaTFvnLA5wD2 | FB group post: Monday final check + present | Mon 12:19pm | 1 | (unset) | no (Hearth) | final check, present post to her | OK 11/23 |
| trig_01QRzrR7jcCEsK812kYBm3Ab | FB group post: Saturday draft | Sat 2:23pm | 1 | (unset) | no (Hearth) | draft Tuesday post silently | OK 11/21 (11/28 did not fire) |
| trig_01YHEvXDkkqW2UoMYAYXunyZ | Black Friday partner sale sweep | 7:13am + 4:13pm = 2/day, ends after 4:13pm Wed 12/2 | 14 | (unset) | no (Hearth) | find partner BF/holiday sales before anyone else | OK 11/25 |
| trig_01PFzZ1kX3AodgNK5a6n5sfm | Focus prompt | 7:52am, 11:52am, 4:52pm = 3/day | 21 | (unset) | no (Hearth) | tell her next 1-3 things + one post for yes | OK 11/25 |
| trig_01RdyYSuZitybEXBeAkTbA21 | ShopMy new-product check | daily 8:45pm | 7 | (unset) | no (Hearth) | find new in-stock products not on ShopMy boards, hand off | OK 11/25 |
| trig_01Cznx5d4FzdTgeom7oCDLqW | FYM nightly ship | daily 9:15pm | 7 | (unset) | no (Hearth, no Chrome) | ship data-only FYM update | OK 11/25 |
| trig_01GoMTkifn9g49Kx3hYe1CFY | Partner newsletter check (weekly) | Tue 2:23pm | 1 | (unset) | no (Hearth) | who is not sending a newsletter in 30 days | OK 11/24 |
| trig_015A8N6gacrmsvjVHv9xJEYK | FYM freshness watchdog | daily 4:34pm | 7 | (unset) | no (Hearth) | live FYM vs built, promised items live? | OK 11/24 |
| trig_01UVF6UxHWjjeZHf7R8PfQwu | People waiting on a reply + site forms | 12:47pm + 6:47pm = 2/day | 14 | (unset) | no (Hearth, Gmail read) | unanswered people, FYM feedback, Share Your Table | OK 11/25 |
| trig_01HBUKi8chySTSWzNZLxUR2A | Code pages date-match check | daily 1:07pm | 7 | (unset) | no (Hearth, curl) | read-only: do 5 date spots agree on every code page | OK 11/25 |
| trig_01MerXk7m2mmnL9sTCfBzVzx | Google codes watchdog + laptop jobs check | 7:20am + 3:20pm = 2/day | 14 | (unset) | no (Hearth) | laptop job missed? cloud check/dates/AIO loss | OK 11/25 |
| trig_01VGmq3LaQg3tesetwWZCvvb | Google AI Overview check (cloud) | 7:20am, 9:20am, 11:20am(full), 2:20pm, 4:20pm, 6:20pm, 7:20pm(full), 10:20pm = 8/day | 56 | (unset) | no (cloud browser) | signed-out AIO records, top 10 quick checks | OK 11/30 03:20Z |
| trig_01KGb5yDna27UXXRivh17Frb | Morning brief | daily 8:10am (UTC 13:10, EST) | 7 | (unset) | no | generic daily brief ("Brief version 107"), push off | OK 11/28 |
| trig_01YC1dqQAppkC1CGHuGg6PkL | Heartbeat | UTC 0,12,15,18,21 = 7pm, 7am, 10am, 1pm, 4pm EST = 5/day | 35 | (unset) | no | generic mail/calendar check-in ("Brief version 107"), push off | OK 11/30 00:40Z |
| trig_01GdnJejrdfaU6NquoXw9WeA | What's new with Claude briefing | Tue + Fri 1:17pm | 2 | Sonnet | no | Claude news for her | OK 11/24 |
| trig_013ZpyRxFivSKPoYTgSvVBU6 | Catch-up (cloud): re-enable + retry missed Google runs | 10:43am, 1:43pm, 5:43pm = 3/day | 21 | Sonnet | no | re-enable device_absent tasks; fire missing morning report | OK 11/25 |
| trig_01WeCbwyCsSuP5p8c39nPtNT | End-of-day desk cleanup | daily 9:23pm | 7 | Sonnet | no | DESK/OVERDUE/HQ tomorrow's top 5, Planoly audit | OK 11/25 |
| trig_01RgaYKMKQwzr9HyiUqHCtFM | Daily HQ cleanup | daily 6:47am | 7 | Sonnet | no | close answered HQ cards, keep Today <=5 | OK 11/25 |
| trig_01Y68dNzLjdvgDFynxik9Nw5 | Weekly release calendar refresh | Mon 7:23am | 1 | Sonnet | no | restock/launch dates and content windows | OK 11/23 |
| trig_01HpSV6bJuJQSJ3aoBjctyhY | Weekly Google & OMM report | Mon 8:37am | 1 | Sonnet | opt (Search Console only if sc fields missing) | weekly OMM/indexing/rank report | OK 11/23 |
| trig_01Ljz8pfZkxWCkLDVtdQ7XjW | Partner watch: launches + restocks | 9:23am, 1:23pm, 6:23pm = 3/day | 21 | Sonnet | opt (browser fallback) | store diff + email + IG, live sheet, group-post drafts | OK 11/25 |


Weekly sum: 112+1+0.23+1+7+1+7+7+49+21+1+1+14+21+7+7+1+7+14+7+14+56+7+35+2+21+7+7+1+1+21 = about 458 recurring runs/week (plus the 7 one-shots).

## Findings

### (a) Duplicates and overlaps
1. Catch-up (trig_013ZpyRxFivSKPoYTgSvVBU6, 3/day) vs Google codes watchdog Part A (trig_01MerXk7m2mmnL9sTCfBzVzx, 2/day): both re-enable device_absent tasks. Catch-up's only other job (fire the morning Google & Revenue report trig_01PoyoyQy1agihh2mahb1vCf, step 3) targets a report task that is no longer in the enabled list and that CLAUDE.md says was stopped Nov 23. So catch-up is now a 21/wk duplicate of the watchdog's laptop check.
2. Watchdog Part B is stale in places: it still expects the laptop report seo/<today> and a "laptop noon indexing job" (both retired Nov 23), and its Part B.4 (verified dates and sitemap lastmod) duplicates the daily date-match check (trig_01HBUKi8chySTSWzNZLxUR2A). Two tasks read the same 5 date spots daily.
3. ShopMy: Daily ShopMy pickup (9:02am, API cross-check of every collection incl. Amazon, stages into FYM) and ShopMy new-product check (8:45pm, reads brand sites vs ShopMy boards, hands off to a Hearth thread) both detect new ShopMy products. The pickup is the one that actually stages them.
4. Partner watch (3/day), Partner coverage owner (daily) and Black Friday sweep (2/day) all read partner stores/email/IG. Coverage runs partner_launch_watch.py and nonshopify_watch.py, the same store diff as partner watch step 0. The BF sweep's source list (brand site, Gmail, IG) is a subset of partner watch.
5. Money reads: Sales check (7/day) is the only task that reads UpPromote/GoAffPro/tiffanybrie inbox. The Daily Google + money read (Main) only re-reads if lastCheck is >90 min old; the chain task and the sales check overlap by design (no replacement), not recommended to cut.
6. Desk cleanup (9:23pm) vs HQ cleanup (6:47am): different files, but both rewrite HQ Today/This week/Albums and both close answered items. Real overlap is the HQ mirroring in desk step 5 vs HQ cleanup's keep/archive test. Not cut (they are named in CLAUDE.md), but a merge candidate.
7. Weekly SEO strategy review (Tue) and Weekly Google & OMM report (Mon) read the same seo/<date> docs. The seo daily docs were written by the laptop morning report that stopped Nov 23, so both weekly reads are now partly stale inputs (they should read aioCloud + money + 00p instead).
8. Dec 1 OMM page bundle reminder (trig_019BXf5kvQB7GftQYLhjePHd) and the daily read both only verify the Month roll task. Low cost (one-shots), left alone.
9. Heartbeat and Morning brief ("Brief version 107", created via http_api, push off, no project prompt) overlap with Focus prompt, daily HQ cleanup and the daily brain; they carry no Mahj Matchmaker instructions at all.

### (b) Running more often than the job needs
- HQ messages: 16/day, each "nothing new" run ends in about 26 seconds, but still 112 sessions/week.
- Focus prompt 3/day posts to a Hearth channel; she has said she only checks main (Claude Duet), and HQ now/vip already carries asks.
- Partner watch 3/day, Black Friday sweep 2/day (sale season ends Cyber Monday Nov 30), Heartbeat 5/day, Catch-up 3/day, Date-match daily, FYM watchdog daily (nightly ship already ships daily).
- Sales check cron still fires 7/day although its own prompt says it was trimmed Nov 25 to 2 light runs (12:04pm, 6:04pm) + close-out. The cron and prompt disagree; the 10:04am run is required by the daily read and the 2:04pm by her "know before 4pm" rule. Not recommended to cut until she says which schedule is real.

### (c) Finished or retired jobs
- Partner newsletter signups (until done) (trig_01Pv841YHm2T6VX7Lc1tkvgY, 7/wk): docs/PARTNER-NEWSLETTERS.md says "Scheduled newsletter task retired" and "no TODO rows left" (Nov 18/24); the prompt itself says to delete the task when no TODO rows remain. Should be disabled.
- Black Friday sweep: self-stops after 4:13pm Wed Dec 2; Cyber Monday ends Nov 30, so Dec 1-2 are tail-end only.
- One-shots in the past: none (all 7 are future dated).
- Catch-up step 3 target (morning Google report) is retired.

### (d) Not on Sonnet
Model blank (not pinned to claude-sonnet-5-5): 21 tasks (6 laptop reminders, After-BF one-shot, all 15 Hearth routines incl. Focus, BF sweep, FB group x2, ShopMy new-product, FYM nightly ship, newsletter check, FYM watchdog, inbox check, date-match, Google watchdog, cloud AIO check, Morning brief, Heartbeat). The 17 explicitly pinned to Sonnet are: HQ messages, SEO review, monthly maintenance, /links, ShopMy pickup, Monday social, newsletter signups, coverage owner, sales check, hand-off reader, What's new, catch-up, desk cleanup, HQ cleanup, release calendar, weekly Google report, partner watch. Nothing is pinned to Opus or Fable, but Hearth/session-bound tasks inherit whatever their channel runs on and update_trigger may not be able to set model on them (needs checking).

## Recommended changes (conservative; none touch sales check close-out, Dec 1 month roll, Dec 2 codes-back, or anything feeding the daily money/Google reads)
See final report for the numbered list with runs/week saved and risk.

### Recommended changes (numbered; runs/week saved)
1. Partner newsletter signups (trig_01Pv841YHm2T6VX7Lc1tkvgY) -> disable (job retired per PARTNER-NEWSLETTERS.md; the weekly newsletter check trig_01GoMTkifn9g49Kx3hYe1CFY covers the rest) -> saves 7 -> risk: a new TODO row would wait for onboarding instead.
2. Catch-up cloud (trig_013ZpyRxFivSKPoYTgSvVBU6) -> disable, and let watchdog Part A (7:20am/3:20pm) own re-enabling device_absent tasks -> saves 21 -> risk: a device_absent task could stay off up to ~8h longer.
3. HQ messages hourly (trig_01TBdZPj3caRQCdJv3Bmpcvh) -> every 2 hours 8:05am-10:05pm (8/day) -> saves 56 -> risk: her HQ answers come up to 2h later (she asked for within the hour).
4. Heartbeat (trig_01YC1dqQAppkC1CGHuGg6PkL) -> disable after confirming it is not a feature she set up (push off, no Mahj content) -> saves 35 -> risk: loses generic mail/calendar check-ins.
5. Black Friday sweep (trig_01YHEvXDkkqW2UoMYAYXunyZ) -> drop the 4:13pm run, keep 7:13am until its Dec 2 self-stop -> saves 7 (this week) -> risk: a late sale extension waits to next morning (partner watch still checks).
6. Focus prompt (trig_01PFzZ1kX3AodgNK5a6n5sfm) -> 3/day to 2/day (7:52am, 4:52pm) -> saves 7 -> risk: no midday nudge.
7. Partner watch (trig_01Ljz8pfZkxWCkLDVtdQ7XjW) -> 3/day to 2/day (9:23am, 6:23pm) after Cyber Monday -> saves 7 -> risk: a launch/restock is flagged up to ~9h later.
8. ShopMy new-product check (trig_01RdyYSuZitybEXBeAkTbA21) -> fold into the 9:02am ShopMy pickup (trig_01EAHSJPWbnXYQiydCrtQg9a) and disable, or run weekly -> saves 6 -> risk: new non-Amazon ShopMy products detected on a lag/less per-brand detail.
9. Code pages date-match check (trig_01HBUKi8chySTSWzNZLxUR2A) -> keep daily through the Dec month roll (about Dec 8), then Mon/Thu only; remove the duplicate date check (Part B.4) from the watchdog -> saves 5 after the roll -> risk: a mismatch could sit 3 days.
10. What's new with Claude (trig_01GdnJejrdfaU6NquoXw9WeA) -> Tuesday only -> saves 1 -> risk: news 3 days later.
11. FYM freshness watchdog (trig_015A8N6gacrmsvjVHv9xJEYK) -> every other day (or Mon/Wed/Fri, 3/wk) because the nightly ship is the daily check -> saves 4 -> risk: a stale FYM goes unflagged up to 2 days.
12. Pin model: set the 21 blank-model tasks to claude-sonnet-5-5 where update_trigger allows (Hearth/session-bound ones may not accept it) -> 0 runs saved, cost only -> risk: low; do not edit prompts, only the model field.
Total if 1-11 adopted: about 156 runs/week saved of ~458 (about 34%). Not recommended: sales check (needs decision on its cron vs trimmed prompt first), cloud AIO check (8/day feeds the daily brain), daily read, month roll, Dec 1 bundle, Dec 2 codes-back.
