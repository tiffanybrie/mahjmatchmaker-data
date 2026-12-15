# Rebuild plan (branch: rebuild)

Source: "the Bible, the Pillars and the rebuild plan" (https://claude.ai/artifact/Wp5D3W8Tk6zUcSrxSP7tG6), all seven calls approved by Tiffany Dec 3 9:00pm.
Changes from the doc: her 24-hour rule replaces every 48 hours; a daily drain of the oldest doable items is added.

Rules for this branch:
- Built by the rebuild session only. Main keeps running the business on partner-catalogs-sqsp, unchanged.
- New files only. No file the daily jobs read is renamed, reshaped or edited here (Main's list, Dec 6 12:10am).
- No Squarespace, Gmail, dashboards or scheduled-task prompt edits. Nothing merges until switch-over.
- Switch-over only after the ten-question test passes, on a day Tiffany picks, with a written undo.
- One line a day in STATUS.md saying what is now true. A day with nothing built says so.
- ALARMS (Tiffany Dec 11): a front-door line starting `BACKS ALARM` or `PARTNER ALARM` becomes ONE hq/now item + ONE push in that sweep (same line = no second item while the first is open). These are not questions for her; they say what is stalled and who owns it.

| # | Step | Target date | Status |
|---|------|-------------|--------|
| 1 | Sort OVERDUE: dead/duplicate, waiting on Tiffany, Claude can do (owner + date) | Dec 6 | DONE Dec 7: all 95 lines checked against the record (overdue-check.md/json): 51 settled (50 proof lines verified against the log), 31 still open, 13 unsure; OVERDUE itself not yet edited (switch-over) |
| 2 | Album and content ledger, Beaumont as row 1, launch gate reads it | Dec 7 | first version built (ledger-albums.md + gate); live-site steps verified, 7 steps still unverified |
| 3 | Partner ledger as the source (from the Dec 3 draft) | Dec 8 | first version built (ledger-partners.md): 47 live code pages read; 19 lack the FAQ date, 1 lacks the verified line; joins to link routes, payouts and Instagram still to do |
| 4 | Product ledger with an owner and a daily number | Dec 9 | first version built: daily number = 63 (product-ledger-report.md); owner proposed, needs Tiffany approval |
| 5 | Daily drain: oldest doable items first, count closed / added / left | Dec 9 | first version built Dec 7 (drain-log.md: Dec 7 closed 37, added 0; oldest doable list) |
| 6 | Proof-of-run table + short front door | Dec 10 | first version built Dec 7: proof_of_run.py (7 jobs, self-test passes, 0 red), front_door.py (8 lines, one count per ledger); Q3 spot checks not automated; hook not wired (switch-over) |
| 7 | One-page rules file, history kept word for word | Dec 11 | first draft Dec 7 (RULES-ONE-PAGE-DRAFT.md, 20 rules citing line numbers; CLAUDE.md copied word for word to rules-history-CLAUDE-md-2026-12-07.md); needs Main and Tiffany review, not condensed from full text of every rule |
| 8 | Ten-question test | Dec 12 | built Dec 7: 10 of 10 answered (Beaumont steps now known not-done from Main, album-overrides.json). Re-run after regenerating ledgers; the answers must not be stale on test day |
| 9 | Switch-over, on her day, with an undo | her pick | not started |

## Every sweep, from Dec 9 (sweep prompt could not be edited: permission denied)
- After reading hq/now + money/<today>: write docs/status/hq-snapshot.json on partner-catalogs-sqsp ({readAt, by, now, moneyToday}), run scripts/checks/hq_fresh_check.py, push, report FAIL lines.
- If FOR-REBUILD.md has "SWITCHOVER ACK": run SWITCHOVER.md steps 3 and 4 the same run.
- Report any SECOND SUBMITTER line from indexing_slots.py.

## Google check, from Dec 10 (Tiffany Dec 9 spec; docs/google/GOOGLE-CHECK-PROMPT.md on live)
Every sweep: list_triggers / get_trigger trig_01LKVpASsSzeqGvWmqSbVGLg. If its prompt starts "Mahj Matchmaker (Tiffany): SIGNED-OUT GOOGLE CODE CHECK, 10 runs a day" and the cron is still "58 12": set cron "CRON_TZ=America/New_York 28 8,9,11,12,14,15,17,18,20,21 * * *" and name "(10 a day 8:28am-9:28pm, desktop app browser)", set HQ aioCloud/schedule.slots = pending_slots, archive hq/now ten item google-10aday-approve-dec09 to archivedTen, write one line in FOR-REBUILD. Never change the cron to 10 a day while the old prompt is in (it would overwrite -b1 ten times).
Every sweep: HQ "Google today" must match aioCloud/<today>.batches; a slot 25+ min past with no batch goes into the report line.
Mondays: recompute aioCloud/top-brands from the last 30 days of money docs (commission), same fields.

## HQ Albums check, from Dec 10 (Tiffany 10:53am)
Every sweep: `db_get hq/albums as_file` -> `MM_REPO=<live checkout>/ python3 scripts/albumreview/hq_albums.py snapshot <file>` (commit docs/status/hq-albums-snapshot.json on the live branch), then `hq_albums.py check`. A [10g] FAIL = "review page not on HQ Albums": add the row + item in that sweep (sweeps may write HQ docs, never code pages) and tell Main in FOR-REBUILD which run skipped it.

## Added Dec 11 (Main's hand-offs of Tiffany's Dec 10 10:23pm - Dec 11 1:00am asks)
| Lane | Owner | What "done" is | Check |
|---|---|---|---|
| New partner acquisition (her 11:16pm: "the easiest low-hanging fruit... left on the floor?") | Main (outreach sends need her ONE batch yes on HQ; she gave none yet: hq/now ten partner-outreach-batch-dec10) | prospect list ranked by "<brand> discount code" demand (docs/partners/PROSPECTS-2026-12.md); weekly outreach; follow-up every 14 days, max 3; approval email -> full onboarding with no yes | registers handoff h-prospects-dec11; partner ledger gets a "pipeline" section (applied / followed up / days since) next |
| Spike watch, both directions (her 11:11pm; Mac+Miller 7 orders unflagged) | laptop sales check (money's one owner) | HQ Money shows "<brand> N orders (avg x): <cause>, ours/theirs" (docs/money/SPIKE-WATCH.md) | rebuild builds scripts/rebuild/spike_watch.py over money/* next sweep with HQ access |
| Money reads GoAffPro ORDER EMAILS every check (Dec 10 miss: YMI x4 $67.59, Miss Mahjong $35 when the dashboard errored) | laptop sales check | a check FAILs when mahjmatchmaker@ has GoAffPro order emails for a day with no matching money rows | to build (needs Gmail read in the check) |
| Google screenshots are the research record (her Dec 11 12:03am) | her shots: whoever receives them; checker shots: the Google check task | README line per image; checker saves the required screens once its prompt changes | scripts/rebuild/screenshot_check.py (front door line) |
| FYM portrait-tablet bug (820x1180, left column cut off; Main 1:00am) | rebuild (FYM releases) | fixed in the next FYM release, gate + independent QA, three places | QA at 820px added to the release smoke |
| FYM: upload your own tiles/mat (her roadmap, her call on timing) | not started; spec first | - | - |

## Added Dec 12
| Lane | Owner | Status |
|---|---|---|
| Table view walls gate [177] + frozen backlog (303) + onboarding Doc step | rebuild | DONE Dec 12 (live f71e256d2) |
| Walls backlog, 7 batches (docs/fym/BACKS-BACKLOG-PLAN.md), ledger + 48h stall alarm (backs_ledger.py) | rebuild | ledger live; building starts Sun Dec 13 10am ET, not before |
| Every partner vs LIVE FYM (partner_fym_live.py), gap rows with owner/due, alarm | rebuild (check) / Main (bring-ins) | check live Dec 12; 62 gaps waiting for owners (h-partner-gaps-claim) |
| 12 Days reels Days 1-6 v3 (cover intro + holiday end card), on HQ + review page | rebuild | DONE Dec 12 (live a05c80c41); Days 7-12 builder starts Sun Dec 13 10:35am ET (reminder trig_01QHThviHWhRopok4pXmpcZk), first due Fri Dec 18 |
| 12 Days reels Days 7, 8, 10, 12 v4 (real album match cards; flip/wall rotate) | rebuild | DONE Dec 13 (live dad8e92e1); on HQ + review page. Days 9 + 11 wait on albums |
| HQ videos are not storage: every HQ post video has a repo copy (hq_blob_backup.py; sweep: db_list posts as_file, run it; FAIL = copy the blob to assets/social/hq-blobs/<post-id>/ + INDEX.json, or add the repo path to config/hq-blob-files.json) | rebuild sweep | live Dec 12: PASS (45 posts) |

## Sweep step added Dec 15 (every sweep, before running scripts)
- Read the live HQ page (read_file paths [index.html]) and, if its version differs from the copy, copy it to site/hq/hq-live.html on the live branch, then run scripts/checks/hq_tab_nonempty.py (static) and hq_data_rules.py (with hq + money db_list dumps). Why: Main's Dec 15 1:15am HQ publish added a silent listener that the gate only saw once the copy was refreshed.
