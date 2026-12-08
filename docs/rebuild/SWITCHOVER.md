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

## Who does what (changed Dec 8: she is not on a timer and is not asked for a word)
Tiffany's Dec 7 "Switch it tomorrow" IS the go. The rebuild session executes steps 1 to 5 itself (this session can push to partner-catalogs-sqsp; Main's two live edits, .claude/settings.json and CLAUDE.md, are done by this session from Main's reviewed text) as soon as the preconditions pass, after the Dec 8 3:47pm sitting is read (check set for 5:15pm ET). If a precondition fails, it does not switch; it writes a blocked row and reports the one thing that fails. After it runs it reports in one line: SWITCHED <commit> or NOT SWITCHED (<reason>), with the undo line. She does nothing and is never asked for a time.
