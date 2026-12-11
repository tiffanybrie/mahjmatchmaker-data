# Signed-out Google code checks: Main owns them (from Dec 7 2026)

Tiffany Dec 7 2026 1:30-1:33am: Duet's cloud AI Overview check is stopped (blocked constantly, burning usage). Duet's old records stay.
Main runs the checks from the built-in browser of the Claude desktop app on her laptop (signed out of Google by her Dec 7 12:13am; location Crestwood KY).

## Rules (unchanged from Duet's)
1. Signed-out proof BEFORE the first search (google.com shows "Sign in", no avatar) and written in `signed_out_evidence`.
2. A blocked, throttled or unread search is written `aio_shown: "not checked"` with the reason. Never a zero, never "no".
3. AI Overview, AI Mode and Google rank are recorded separately. A code is tied to a source only after the source page is opened.
4. Top 10 earners get the most checks; steady / minor brands less often (aioCloud/steady-brands).
5. Her laptop is only reliably open noon-5pm ET: checks are planned inside that window.
6. Usage: one batch a day unless she asks for more.

## Where results go (same place and shape Duet used, so the 3:20pm watchdog Part B needs no edit)
- HQ `aioCloud/<YYYY-MM-DD>`: `{date, batches:["<date>-b1", ...]}`
- HQ `aioCloud/<date>-b1`: `{date, batch, at, finished_at, runner:"Main, signed-out Claude desktop app browser (her laptop)", planned:[queries], signed_out_evidence, notes, carried_in:[], screenshots:[], searches:[{query, brand, code_word, checked_at, aio_shown, aio_text?, codes_named, codes_named_count, mahjmatch_named, place, first_in_opening_sentence, mahjmatchmaker_cited, mahjmatchmaker_cited_pages, sources, web_position, web_top8, footer_location, notes}]}`
- Findings and the "why" still go in docs/google/00p3.

## Daily batch (must be written before 3:20pm ET)
10 top brands "<brand> promo code" (OMM, Bam Bird, Miss Mahjong, My Fair, Anders Ruff, Mini Mahjer, Peace Love, Hip Hip, Mahj Mood, Virora) + "coupon code" for Oh My Mahjong, Bam Bird, Miss Mahjong = 13 searches.

## TIFFANY'S OWN CHECKS ARE LOGGED (Tiffany Dec 10 11:00pm: "Make sure mine make it in. But note it as mine.")
Whenever she sends a check (screenshots of a signed-out "oh my mahjong discount code" search or any brand), the chat that receives it writes it into HQ the same turn as its own batch: aioCloud/<date>-b<n> with "source": "tiffany", runner "TIFFANY'S OWN CHECK", slot "<time> ET (Tiffany)", same search fields (unknowns null, never guessed), and adds the id to aioCloud/<date>.batches AND aioCloud/<date>.tiffany_batches. Never discarded. Reports show them SEPARATELY from the scheduled checker, e.g. "OMM: checker 3 of 9, Tiffany 2 of 2", so patterns between her results and the checker's are visible. The scheduled task's step 7 alert must compare only against checker batches (source not "tiffany").
Backfilled Dec 10: 2026-12-09-b2 (10:27am), 2026-12-10-b10 (10:50am), 2026-12-10-b11 (10:16pm).
- Her SCREENSHOTS are kept too (Tiffany Dec 10 11:56pm): every screenshot she sends of a Google check is saved the same turn to docs/google/tiffany-checks/<date>/ as JPG with a README describing what each shows, and the batch notes point to it. Uploads in a chat expire; the repo copy is the record for later analysis.
