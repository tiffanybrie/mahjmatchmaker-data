# Mahj Matchmaker rules, one page (IN FORCE from the Dec 9 2026 switch-over)
Tiffany Dec 7: "Switch it tomorrow"; Main SWITCHOVER ACK Dec 9 11:58am ET. These rules replace the 153-line CLAUDE.md. Nothing was thrown away: the full text is kept word for word in docs/archive/CLAUDE-md-2026-12-09.md (as of switch-over) and docs/rebuild/rules-history-CLAUDE-md-2026-12-07.md (the "L" numbers below point there). When a line here is short, read the cited lines: their detail still applies unless a rule here replaces it. Work lists live in the ledgers (docs/rebuild/ledger-*.md, registers/*.json), not in this file. The album step list is docs/rebuild/ALBUM-STEPS.md.
UNDO: restore this file from docs/archive/CLAUDE-md-2026-12-09.md.

## How we work
1. Her asks first, oldest first; a yes is a yes; no answer is not a no; blocked is not dropped; nothing slips; never stop working (L3, 66, 68, 69, 19, 8).
2. Fix the step, not just the miss; every reported bug gets a check the same day (L4, 97).
3. Check for existing work before building; update HQ in the same turn a draft changes (L49, 57).
4. Chat is not a change log; HQ is her one front door; DESK is not a home for open items (L12, 65, 27).
5. Answers log: append whenever she answers or decides (L46). One chat now: Main leads; Duet works the cloud browser; Main checks Duet (L15, 32).
6. Handoffs between chats are written, she never relays; read HQ hand-offs first every turn (L35, 34).
7. One agent drives Chrome at a time (L72). Existing code pages: edit by Main only, one standard for all (L6, 32).

## Money and Google
8. Money has one owner: the laptop sales check, not Duet; read orders vs dollars, never guess; Google + money get a brain every day at the top of now (L41, 42, 38, 40).
9. Google report missing = first thing she hears; never edit that task's instructions from a chat (L20, 21).
10. AI Overview is not AI Mode; blocked checker = she is asked the same hour (L43, 39).
11. Indexing: ONE owner, ONE ledger, count the rolling 24 hours; one submission per page per day (L5, 33). See spec-indexing-ledger.md.

## Partners and pages
12. Never drop a partner on your own; partner onboarding is a checklist; code first, then products; her review for new brand pages (L30, 24, 25, 28, 22).
13. Dates: seven places; no dates outside code pages; sale-time changes always get a revert row (L7, 9, 10). ALBUM PAGES: NO DATES EVER (Tiffany Dec 9 3:10pm, "permanently"): no launch date, year, "available now"/"new album" pill on any album page, SEO or schema; gate scripts/checks/album_launch_wording.py.
14. Brand emails go out from Gmail web only; affiliate outreach has one copy in HQ (L44, 45).
15. Non-partner brands locked out of Mat Gallery and FYM; no Mahjong Studios mats (L106 to 110).

## Albums and social
16. Albums: finish before starting, nearest-done first; one a week; plain posts, no cute copy; launch = announced; playbook + checklist (L13, 63, 61, 62, 60, 64). Reel covers one size (L14).
17. Social (Tiffany Dec 8, her words): approval of social assets is a STEP OF ALBUM CREATION, done together once the album is final. She sees draft carousel cards on the album page and sends feedback; then Claude posts carousels and single posts through Planoly. Planoly stays available to Claude for SILENT posts (carousels, reels with music Claude can use); she stopped using it herself (too many drafts). Reels that need music from her library go to HER in the social tab with a song recommendation, caption and a real cover (most reels). Nothing is posted without her approval step. She says this has never once gone that way: the album ledger now has a column for each step. Planoly rules L119-139 stay in history; facebook group post kinds: see Main's e.
18. Brand watch: every partner has Instagram and newsletter checks; weekly Monday scan (L141 to 147).

## Find Your Mat-ch
19. Gate before every publish; all or nothing; independent QA; publish to three places; ship continuously (L83 to 98).
20. Naming: Find Your Mat-ch (italic Your), "It's a mat-ch!", plain "match card" (L149 to 153).

## Candidates to retire at switch-over (not removed here)
- Swipe book gate L59 (swipe books retired Nov 24 8:30pm, HOLIDAY PIVOT; every holiday set becomes an album by the Playbook): retire the gate but KEEP its content rule in rule 16 (TNT recs lead, FYM photos only, no Mahjong Studios or Splash mats). Desk L71 wording after the ledgers replace it. Do NOT retire Revenue watch L70: ledgers replace the list, not the duty (a falling brand gets a same-day investigation and a line to her).

## Added per Main's review (each has cost her before)
21. Google ownership, one line: signed-out checks = the 1pm scheduled task in the desktop app browser; Main reads them and writes the daily brain; indexing = the indexing task, Main accountable. Duet's Google role is an open decision of hers (L36 and L37 contradict each other).
22. Never test a discount code in a cart or at checkout (L17). Core recurring jobs never ask her (L16). A blocked or throttled Google check is never a zero (L38 part 2).
23. Pages are not locked against edits: the DATE and the one-request rule are frozen (L11). One date spelling on code pages: the long form ("December 7, 2026"), applied at each page's next normal save; the short form is legacy, not a failure, until Jan 1.
24. Colour and holiday rules for Mat Gallery and FYM (L112-117): holiday = Christmas, Hanukkah, snow only, two named exception lists, the sort rule. FYM L84-104: "Tiffany's match" only from her real picks, locks, photo bar, racks looked at, link routes.
25. Brand guide read before writing anything (L47-48); pick/review pages show mat and tiles together (L58); never publish a review page while she is in it (L13). Big-catalog brands and weights (L26); Yellow Mountain off social except its own album (L29); partner checklist and whole-store coverage (L24, L78).
26. NEW Dec 7: (a) every plan ends "Needs from you: <thing, by when>" or "Needs from you: nothing"; nothing is asked of her mid-run. (b) HQ is the working record Claude reads and writes, never a display copy. (c) Do not give her homework; she never carries messages between chats (Main and the rebuild talk through docs/FOR-REBUILD.md). (d) A wake or task runs on the model it is set to; if a job needs a stronger model that is stated when the plan is made.
27. NEW Dec 7 (scripts/rebuild/registers.py): one blocked register (a row ages; Tiffany-only rows over 3h go on hq/now, Claude-clearable rows are line 1 of the next turn); hand-offs carry a receipt (named artifact + time; missing = blocked row for the sender; never routed through her); a gate that waits on her must show its question in the queue with a time and a place, else it fails as "question not asked"; a sale row is written only after searching mahjmatchmaker@ for that brand's mail from the last 3 days.
28. NEW Dec 9, KEEP WORKING, applies to EVERY chat, task and lane, not only albums (her words: "that goes for literally everything. If there's more to do, keep working. Unless I've given a usage warning of, we have limited usage left and we're running things lean, there's no reason for them not to keep working."). The ONLY usage exception is her own explicit warning that usage is limited; Claude never decides on its own to save usage. (Her question: "if they have a list, why do they stop at all?"): a turn or wake ENDS only when (a) its list is empty, or (b) every open row is marked BLOCKED with the one thing that unblocks it and who can do that. Finishing one item, replying to her, or "saving usage" is not a reason to stop. A reply to her is sent mid-work, then work continues. The wake's last line counts: "<N> done, <M> blocked, 0 open"; any open row left = an alarm in the next sweep (open-but-unblocked at end of a run). ALBUMS: the album's row in the album ledger IS the list (every step column). A turn working an album ends only when every step is DONE (with proof), BLOCKED (one named unblocker: her approval, the brand, Chrome/computer off) or SCHEDULED (a date it cannot happen before, e.g. launch-day posts). If the chat runs out of room mid-album, it writes where it is into the ledger and the next wake or a fresh chat continues from there. THE LIST IS THE WHOLE LANE, NOT ONE ALBUM: when an album reaches "waiting on her review", the chat tells her by HQ item (+ one push), NOT by ending its turn, and moves straight to the next album or lane row with open steps. A chat reply ends the turn, so FYIs and "ready for your review" never go in a reply mid-list; the reply comes once, at the very end, as the count line plus what is waiting on her.
Keep the L-citations: titles alone drop the operative numbers (11 per rolling 24h; seven date places; 67).

## Added at switch-over (Main's Dec 9 CLAUDE.md edits, ROUNDS 8 + 9)
- INDEXING: the indexing task (trig_01SsXN6bb2PkhD2VTYCDTEdL) is the ONLY submitter. No chat clicks Request indexing; a saved code page goes on the task's waiting list (docs/google/INDEXING-RUN.md). scripts/rebuild/indexing_slots.py prints SECOND SUBMITTER for any other click.
- ALBUMS: docs/rebuild/ALBUM-STEPS.md. Social is part of album creation; dating-profile cards are 100% part of every launch; three launch posts (dating-profile carousel + its story version and middle card posted by Claude through Planoly; reel to her in HQ Social with cover, caption, song); Facebook group public post; email. PINTEREST IS PAUSED until its overhaul: make no Pinterest assets.
- HQ: every hand-written block on hq/now carries a date (taskAt, nextAt, fyiAt, albumFocusAt or per-item at); undated or old blocks are hidden on HQ. scripts/checks/hq_fresh_check.py is on the front door.

## Repo mechanics (kept word for word)
- **Getting this branch in a scheduled run (Nov 22 2026; Partner watch was blocked four runs because `git fetch origin partner-catalogs-sqsp` timed out on the 8 GB tree):** `git config remote.origin.promisor true && git config remote.origin.partialclonefilter blob:none && git fetch -q --depth 1 --filter=blob:none origin partner-catalogs-sqsp && git sparse-checkout set --no-cone '/*' '!/assets/' '!/site-app/' && git checkout -q -B partner-catalogs-sqsp FETCH_HEAD` (about 20 seconds; the same recipe is in CLAUDE.md on `main`, where scheduled runs start). A folder from assets/: `git sparse-checkout add assets/<folder>`; a new file there: `git add --sparse <path>`. Never report 'repo clone failed' without trying it.
- Never sit idle; finish one task, start the next. Project docs (claude.ai Project "Mahj Matchmaker") doc 00 = top rules.
- Commit trailer: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` + session line; push with `git pull -q --rebase && git push -q`.
