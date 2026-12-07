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
