# Switch-over (step 9): plan and undo. Tiffany Dec 7: "Switch it tomorrow" (Tue Dec 8). Main's advice: after the 3:47pm indexing run has been read, about 5:30pm ET.

## Preconditions (all checked the same day, by script, before anything changes)
1. Regenerate ledgers, then `ten_question_test.py` = 10 of 10 (it reads live data; a stale pass does not count).
2. `registers.py` runs; every alarm is either cleared or shown on hq/now.
3. `proof_of_run.py` shows 0 red; the Dec 8 3:47pm indexing sitting read (ledger + contradiction check).
4. This undo exists and the tag below is made.

## Steps (each is additive; nothing a scheduled task reads is deleted)
1. TAG: `git tag pre-switchover-2026-12-08 origin/partner-catalogs-sqsp` and push the tag. This is the undo anchor for everything below.
2. COPY IN (new files only): docs/rebuild/*, scripts/rebuild/* from branch `rebuild` onto partner-catalogs-sqsp. One commit: "Switch-over 1: rebuild files".
3. FRONT DOOR: scripts/hooks/front_door.py output is cut to the short version (scripts/rebuild/front_door.py: about 8 lines plus register alarms). The old script is kept as scripts/hooks/front_door_old.py. One-line change in .claude/settings.json. Main does this edit.
4. RULES: CLAUDE.md replaced by docs/rebuild/RULES-ONE-PAGE-DRAFT.md (v2); the whole current CLAUDE.md is kept word for word as docs/archive/CLAUDE-md-2026-12-07.md (copy already in docs/rebuild/rules-history-CLAUDE-md-2026-12-07.md). Main does this edit.
5. OVERDUE / DESK: they are NOT deleted at switch-over, because scheduled tasks read them. They stop being printed by the front door; the ledgers, drain-log and registers are the working lists. A later cleanup retires them once no task reads them (check with `grep -r "OVERDUE.md" scripts .claude` and list_triggers prompts).
6. NOT changed at switch-over: any scheduled-task prompt (needs her device approval), any code page, anything that writes to a code page.

## UNDO (one of these, in order of size)
- Front door only: restore scripts/hooks/front_door_old.py as the hook in .claude/settings.json (one line).
- Rules only: restore CLAUDE.md from docs/archive/CLAUDE-md-2026-12-07.md.
- Everything: `git revert` the switch-over commits (steps 2 to 4), or `git checkout pre-switchover-2026-12-08 -- .` on the branch. The tag is the known good state.
- Nothing in steps 1 to 5 touches Squarespace, HQ, Gmail or task prompts, so undo needs no approvals from her.

## Who does what (Dec 8, revised: SILENCE IS NOT CONSENT)
Tiffany's Dec 7 "Switch it tomorrow" is the go for the day; she is not asked for a word or a time.
Main must POSITIVELY acknowledge: a line "SWITCHOVER ACK <time>: <anything in flight on CLAUDE.md, .claude/settings.json or code pages, or none>" in docs/FOR-REBUILD.md on partner-catalogs-sqsp (registers.py tracks it as hand-off h-switchover-ack, due 5pm ET). If Main has not acknowledged, Main may not have read this, so:
- Steps 1 and 2 (tag, copy new files in) still run: they are additive and change nothing Main reads.
- Steps 3 and 4 (front door, CLAUDE.md) WAIT. They change what Main's chat is told on every message while its context may still hold the old rules and an unfinished edit.
- The report says: "PARTLY SWITCHED <commit>: files copied, front door and rules waiting for Main's acknowledgement" and puts one line on hq/now: "Open Main once and say: read docs/FOR-REBUILD.md and acknowledge". That is the only thing asked of her.
If Main acknowledges, steps 3 and 4 run the same minute. If Main reports something in flight, they run after it lands.
