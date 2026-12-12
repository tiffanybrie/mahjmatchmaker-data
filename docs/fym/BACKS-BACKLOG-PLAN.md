# Table view walls backlog: plan (Dec 12 2026)

Owner: the rebuild session (Claude Code). Asked by Tiffany Dec 11 after docs/fym/backs-audit-2026-12-11.md.
**Start: Sun Dec 13, 10am ET, not before (her call: usage is tight until the reset).** Nothing below is built before then.

## What is already done (Dec 12)
- **Gate [177]** in builder/fym_gate.py (scripts/checks/fym_backs_check.py): a release fails if any visible tile set has flat colour, a tiny crop (<100 px a side), no backs entry, or a patch file that cannot be opened, unless the set has an exception with a written reason in config/fym-backs-exceptions.json.
- **Frozen backlog:** the 303 sets already flat in live 1.25.21 are listed in that file. The list is dated Dec 12 and may only shrink: a set added later fails the gate. (The audit said 301; the gate is stricter on two small lazy patches, Miss Catrina 140x90 and Miss Darling Cameo Blue 126x80.)
- **Onboarding:** the step is in her Google Doc (Full Brand Onboarding Procedure, Find Your Mat-ch section and the done-list) and in docs/BRAND-ONBOARDING.md. Every adds script ends in the gate, so a new brand with flat walls cannot ship.
- **Ledger + stall alarm:** scripts/rebuild/backs_ledger.py reads the LIVE build every sweep (3 a day) and on the front door. It writes docs/rebuild/ledger-backs.json/.md (on the rebuild branch), one row per brand. It alarms when the active batch makes no progress for more than 48h, when a brand's live count goes up, or when the live build can't be read. The sweep turns an alarm into one hq/now item and one push.

## Batches (one FYM release each; order = brands she named, then commission since Oct 1)
| Batch | Brands (sets with flat walls in live 1.25.21) | Sets |
|---|---|---|
| 0 | Mah Jongg Maven 25 (already cut in 1.25.22, staged; ships with it) | 25 |
| 1 | Oh My Mahjong 26, My Fair 16, Bam Bird 3 | 45 |
| 2 | Bespoke 30, Mac + Miller 4, Virora 14 | 48 |
| 3 | Sweet Jojo 27, Miss Mahjong 4, Anders Ruff 6, Bird & Bamboo 6 (2 have no backs entry) | 43 |
| 4 | Yellow Mountain 15, Peace Love 8, Mahj Mood 7, Mahj Squad 5, Hip Hip 10 | 45 |
| 5 | Middle & Main 7, Maison Mahj 6, Charleston 3, Bam! 18, Mahj Pit 3, Royal Mahjong Society 12 | 49 |
| 6 | Amahj 11, Let's Mahj On 13, Sunday 6, Tala 5, Averill 5, Noli June 4, Mahjong Co. 1, YOLO 1, Brewtifully 1, Lemondrop 1 | 48 |

Inside each brand, patterned, sparkle and pearl backs go first (ledger `order`). Names are the first sort; the builder moves a set up when its photo shows a patterned back.

## Each batch, every time
1. For each set, open every listing photo (`/products/<handle>.json`, or the WooCommerce API for Maven) and find a real back face. Cut 2x2 patch sheets with builder/table_view/patch_sheet_nov20.py, at 260-300 x 400 like the Nov 20 sheets.
2. If no photo shows the back, add an exception with that reason ("checked N listing photos: none shows the back"), never a flat colour. Tiffany sees the exceptions in the release note.
3. Build. Drop the fixed sets from the frozen backlog. Run gate [177] and the full gate: 0 new problems against the live build.
4. Independent QA by an agent that did not build it: Table view at 390px and desktop, with a contact sheet of every new wall.
5. Ship to the three places, then warm the pinned jsDelivr URLs. Set `staged`/`staged_at` in the ledger when the build is staged; the live count falling is what clears the batch.
6. Write a FYM-VERSIONS.md row. The ledger shows the brand at 0.

Pace: one batch every 48h at most. The stall alarm fires past that.
