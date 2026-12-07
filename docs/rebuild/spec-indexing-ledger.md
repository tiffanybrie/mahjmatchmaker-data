# Spec: indexing request ledger (from Main, Dec 7 evening; Tiffany's decisions in docs/ANSWERS.md Dec 7 5:37-5:51pm)

## What failed (Dec 7)
- OMM request OK 5:14pm ET; /faq refused 5:16pm "Quota Exceeded". A scheduled code-pages task had made 10 requests 3:07-3:38pm. Nobody traced it. Same on Dec 5 (Dec 4's 11 requests were still inside 24h).
- December month roll: 37 of 48 pages done on Dec 7 (Dec 1: 14, Dec 2: 0, Dec 5: quit after one refusal, Dec 6: 2 pages, reason "browser slow" not credible).

## Facts the ledger must encode
1. Limit is ~11 accepted requests per ROLLING 24h; each slot frees 24h after its own request. Not a daily reset.
2. A refusal means "too early": wait until the oldest request ages out; never stop for the day.
3. Run time drifted (12:10pm Nov, 12:15 Dec 4, noon Dec 5, 3:07pm Dec 7); count forward from actual request times.
4. Requests matter: Google mostly crawls when asked; saved-not-requested pages can sit unread for weeks.
5. Each code page = two saves (code block, then SEO description), back to back, then read back.

## Guarantees
- One store, in HQ, that the submitter writes in the same step as the click and reads before every request. Not written = not made.
- Slot math: count in last 24h, next free minute, reserve slots for a planned multi-page save BEFORE the first save.
- Page states: saved-not-requested -> requested -> crawled (Google's last-crawl time read back). Saved-not-requested surfaces until cleared.
- Refusal while the store shows a free slot = contradiction: stop the run and report.
- A sitting that ends with pages waiting = failure visible on HQ the same day.
- HQ Google tab is drawn from this store.
- ONE owner for submitting; Tiffany is not in the loop (no model switching, no mid-run approvals). Bounded job: month roll until done, then top earners weekly (Mondays), plus new pages the day they go live.
- Model for the owner still open; requirement: an unexplained refusal can never be shrugged off.

## Answered Dec 7 (Tiffany)
- Who moved the code-pages task to 3:07pm: Main asked her yes early Dec 7 (~2:11am ET) to move it out of the way of the planned noon OMM + FAQ submission; she said yes on his recommendation. So the move was a Main proposal, and its side effect (the task's 10 requests taking the slots) was not checked.

## Still unknown
- Why Dec 6 stopped after 2 pages; requests Nov 24-Dec 2.

## Main's stopgap (partner-catalogs-sqsp): docs/google/INDEXING-LEDGER.md, scripts/checks/indexing_slots.py, trigger trig_01SsXN6bb2PkhD2VTYCDTEdL OFF. Rebuild to absorb or replace. NOT yet read by this session (fetch was slow).

## Tiffany's account: the model switch nobody warned her about (Dec 7)
Her view: the plan needed Main back on Fable for the noon OMM + FAQ indexing task. She was never told the plan would fail if she did not switch the model, so she assumed it was all on track and only saw the failure late in the afternoon. Rebuild rule drawn from it: a plan that depends on a model, mode or setting being changed by her must say so at the moment the plan is made, and the run must check its own model at start and report "wrong model" at once, not fail silently.

## Main's change, Dec 7 6:30pm ET (answers part of paste item 9)
- trig_01SsXN6bb2PkhD2VTYCDTEdL is now "Code pages + indexing sittings (1st-10th + Mondays)", ON, cron 3:47pm ET on days 1-10 and every Monday (next Dec 8, 9, 10, 14). Prompt replaced and re-signed; it is the ONLY submitter and follows docs/google/INDEXING-RUN.md (file wins over prompt).
- Defined by files on partner-catalogs-sqsp: INDEXING-RUN.md, INDEXING-LEDGER.md, indexing_slots.py. Hook: docs/google/INDEXING-HQ.md (not yet created) will point the task at the HQ store when ready.
- Model still Sonnet 5.5 (cannot be patched from a chat). Main will read the Dec 8 run and report if Sonnet did it cleanly.
- Loose end: one-off wake trig_01V8LDdFViEDDVjEcDpkhH6B (Dec 8 3:45pm) could not be switched off; Main will not submit.
- First run list (Dec 8 3:47pm): /faq, then code pages still on November dates; 10 slots free about 3:15-3:43pm. Hand-work pages excluded.
- Rebuild's slot checker now reads Main's live ledger by default. Still open: the HQ store (INDEXING-HQ.md).
- Check after Dec 8 3:47pm run: indexing_slots.py (contradiction check) and the ledger for 'FAIL' short-day items.
