# FYM auto release: the one job that keeps Find Your Mat-ch current

Tiffany, Dec 16 2026: "one owner and one scheduled job that does the whole thing on its own: stock check, add new partner products under
the documented FYM rules, photo checks, build, gate/QA, publish live, and log every product on the What Went Into the App page.
It ships without asking me. New products and stock never wait on my yes. Only changes to how the app looks or works need my preview.
If a run can't ship, it says exactly what blocked it, once."

**Owner:** this job (scheduled task "FYM auto release", daily). It only adds products, refreshes stock and fixes data. It never changes
how the app looks or works. A change to the app's look or behaviour is not this job's work: it goes to Main for her preview.

## Steps (each prints one line; stop at the first step that fails, then go to BLOCKED)

0. `bash scripts/fym/auto/setup.sh` from the repo the session started in. It makes /tmp/fymrepo (partner-catalogs-sqsp, no site-app/assets
   except assets/tiles) and /tmp/fymfsp (fym-site-preview release folders). Run every later command from /tmp/fymrepo.
1. `python3 scripts/fym/auto/prep.py`. It reads the live build, re-reads stock from every store, diffs every partner store's catalogue
   against the app (plus the open rows of config/new-products-ledger.json and config/fym-pending-queue.json), applies the hold rules
   (rules.json; products held by the big-brand cap or pulled last run come back from config/fym-auto-carry.json, which build.py
   keeps), downloads up to 8 photos per product (every photo is looked at before a pull) and draws /tmp/fymauto/sheets/NN.jpg.
2. PHOTO CHECK, by eye (docs/FYM-PHOTO-PROTOCOL.md). FIRST run `python3 scripts/fym/auto/merge_decisions.py --need`: products whose
   photos are unchanged since an earlier check get that decision from config/fym-auto-decision-cache.json (Dec 26: the same ~26
   held-back products were re-checked daily); give checkers only the ids it lists, by sheet. Split those sheets into groups of about 9 and start one
   general-purpose subagent per group, all in one message (parallel). Each subagent's prompt: "Read
   /tmp/fymrepo/scripts/fym/auto/PHOTO-CHECK-BRIEF.md and follow it for sheets NN..MM." Each writes /tmp/fymauto/decisions/sNN.json.
   Then `python3 scripts/fym/auto/merge_decisions.py` writes /tmp/fymauto/decisions.json and lists any candidate without a decision;
   check those sheets yourself until it says 0 missing. The rules the brief applies:
   - pick the photo letter that shows the WHOLE product, flat and top-down if there is one (mats: the whole mat; tile sets: the tiles;
     racks: the rack on a plain background).
   - mats: `cls` "A" when that photo is a flat top-down shot of the whole mat, else "C" with `why` (Table view greys it out).
   - tile sets: `back` = the tile BACK colour as #rrggbb, read by eye; `back_photo` + `back_box` (fractions) around the tile backs when a
     photo shows them (that becomes the Table view wall patch, at least 100 px each side), else leave them out (a flagged plain wall).
   - racks: `rf` finish, `pq` racks in the set, `len` inches. Only a rack on a plain background passes (it is cut out automatically).
   - `hol` true only for Christmas, Hanukkah or snowy winter designs (CLAUDE.md rule 24).
   - `ok: false` with a short reason for: packaging, watermark across the product, personalised/custom sample, ad graphic, close-up that
     hides the product, a card-game or desk mat, a duplicate of something already in the app, tile sets whose tiles are too small to see,
     anything mini or travel. When in doubt, pull it. A pulled product is listed on the page with its reason and is checked again next run.
3. `python3 scripts/fym/auto/build.py`, then `bash scripts/fym/auto/gate.sh`. The gate rule is NO NEW FAILURE against the live build
   (gate_delta.py; live itself carries old failures). A NEW or GREW line caused by an added product: set that product `ok: false` with the
   gate line as the reason, rebuild, re-gate. Any other NEW line: BLOCKED.
3a. RACK CUT-OUTS: if gate.sh stops with "RACK REVIEW" (exit 3), open /tmp/fymauto/racks.jpg with the Read tool. Every rack is drawn on
   white and on navy: approve only when each cut-out has clean edges, no leftover background box, no missing rack parts. All clean:
   `python3 builder/fym_rack_images.py /tmp/fymauto/gate-new-full --approve`. Any bad: set that rack `ok: false` ("rack cut-out not clean") in
   decisions.json, rebuild, then approve the rest the same way. Re-run gate.sh.
   (Dec 31: after the gate's dup_art step pulls a twin, REBUILD ONLY: never re-run merge_decisions.py, which rewrites decisions.json
   from the sheets and undoes the pull. Renames for look-alike titles go in decisions.json as "name"; build.py stops on new cards that
   read the same in their first 30 characters.)
4. INDEPENDENT QA: start a subagent (Agent tool, general-purpose) that did not build it. Prompt: "Independent QA of the FYM auto release in
   /tmp/fymauto. Run `python3 /tmp/fymrepo/scripts/fym/auto/qa.py /tmp/fymauto/gate-new /tmp/fymauto/gate-live`, then open every PNG in
   /tmp/fymauto/qa with the Read tool and look: every added product shows a real photo of that product, the start screen and cards look
   like the live app, no broken image, no overlapping text. Judge every 'near (for QA)' and 'tile set near (for QA)' line the gate's
   DUPART step printed (copy them into the prompt): same artwork as the app's product = pull. Answer SHIP or HOLD with the exact
   reasons." (Dec 25: dup_art pulls mat twins itself but only LISTS tile-set look-alikes; QA decides those.) (Dec 27: when summary.json notes say 'inline photos moved into the photo chunk', the prompt also asks QA
   to open 5 of those tile sets (Mah Jongg Maven sets added Dec 11, Oh My Mahjong Year of the Goat) and see their tile pile draw, and
   that index.html is smaller than live by about 60 KB.) HOLD: fix what it names (usually
   pull the product), rebuild, re-gate, QA again (at most 2 rounds), else BLOCKED. A round whose ONLY change is pulling products QA
   named does not count against the 2 (Dec 18: three QA rounds that each found a few more duplicate mats blocked a whole release of
   87 products); up to 5 such pull-only rounds, then ship what is left. Tell the QA agent: do not pip install anything (Dec 18 a QA
   agent installed Playwright into the system Python and 8 gate checks changed their error text); qa.py already has a browser.
5. `python3 scripts/fym/auto/publish.py /tmp/fymrepo`. Assets commit, pinned index commit, jsDelivr warm, live.json flip, live verify.
   Then, same run:
   - What Went Into the App (artifact 9aa7049a-d58f-4b45-85e8-8b602915d513): publish_files with /tmp/fymauto/page/log-<n>.json staged
     under /home/user/outbox (as `log-<n>.json`), then edit_version index.html: insert the text of /tmp/fymauto/page/entry.js right after
     `const RELEASES=[`. Delete the outbox copy.
   - `python3 scripts/watch/new_product_ledger.py` (rows flip to fym true), then mark config/fym-pending-queue.json items that are now in the
     app as "in FYM <version> (auto)".
   - commit the repo records (config/, builder/fym_flags/, docs/FYM-VERSIONS.md, docs/status/fym-auto.json) to partner-catalogs-sqsp.
6. Write docs/status/fym-auto.json every run, shipped or not: {date, live_before, live_after, added counts, stock counts, held, rejected,
   blocked: null | "<reason>"}. The rebuild sweep's proof-of-run table goes red when it is older than 30 h.

## Her fixes (ride the next release; this job does not write them)
- builder/fym_fix_jan02/tour.py + tour.js (Tiffany Jan 1 2027 10:26pm: the tutorial "lets you click other things while the navy box is still up", it jumps around, and the three views are not shown well): one thing lit at a time, nothing else works, one step each for Table view, Up close and Aerial, same path from tiles or a mat (the old one dead-ended from a mat). Gate [35] runs builder/fym_tour_lock_check.py. QA: open the tour on the preview from both doors.
- builder/fym_fix_jan02/notes.py (Main, Jan 2 2027 customer walk): shoppers saw our own photo notes ('checked 6 listing photos: room renders and a gaming graphic'). Now one plain line, at the top of the picture where the X and heart buttons no longer cover it. The reasons stay in the data.
- builder/fym_fix_dec30/vault4.py (Tiffany Dec 30 9:09am: "Yes, I want Shangri-La, Preppy Soiree, Lilac Soiree, and Spring Love in the app"):
  adds the four retired Oh My Mahjong album sets once. QA: all four open from the tile search, tile circle filled, racks and walls draw.
build.py applies each script listed in its "HER FIXES" block to the new index before the gate. Each is something Tiffany asked for in her own
words, written and tested by Main, idempotent. A line "HER FIX NOT APPLIED" never blocks the release: ship the products and put that line in
docs/status/fym-auto.json `blocked` so Main hears it.
- builder/fym_fix_dec18/tilerack12526.py (Tiffany Dec 18 5:47am): Classic Tortoise and East Meets West Tortoise Shell (Bam Bird Boutique)
  suggest Bam Bird Boutique Lucite - Tortoise racks first on every mat ("it should be our first pick. And it is my pick").
  QA: on either tile set, the first card's racks are the Bam Bird tortoise racks.
- builder/fym_fix_dec18/badpatches12526.py (Tiffany Dec 18 6:27am): removes five wall patches that show several tiles (Miss Darling
  Tortoise, My Fair Cafe Series, Sunday Unlabeled Dragons, Averill Christmas Gift, Mac + Miller Ember Fire Ivory); plain back colour
  until the backs job cuts a one-back patch. From now on build.py and backs_build.py refuse such a patch by machine
  (scripts/checks/wall_patch_check.py), whatever the by-eye check said.

- builder/fym_fix_dec18/plumage_photo12526.py (Tiffany Dec 18 6:21am): the Britt Mills Plumage neoprene mat uses the correctly
  centred Plumage photo (its own crop cut the mat's left side off).

- builder/fym_fix_dec29/rackrule.py (Tiffany Dec 29 3:21am): large-format tiles get 20-inch racks only; small tiles 18.5 or longer
  (T.lg). QA: on Apres Mahj (Maison Mahj) every suggested rack is 20 inches. builder/fym_fix_dec29/photos.py (same message): flat mats and
  tile photos that fill the circle, applied once from config/fym-photo-fixes-dec29.json.

- builder/fym_fix_dec29b/tonal.py (Tiffany Dec 29 8:39pm): Miss Darling Tortoise walls re-cut from four real backs and tone-matched to
  Miss Mahjong's blonde tortoise racks ("the same blonde, so they have to be tonally the same"); the Aerial tile circle always fills
  (a wide tile photo was letterboxed). QA: Luna mat + Miss Darling Tortoise in Table view, walls and racks read as one tortoise; in Aerial
  the circle has no white band above or below.

- builder/fym_fix_dec30/sharp.py (Tiffany Dec 29 8:43pm: blurry saved match card): 95 Table view rack drawings (87 Bird & Bamboo, 8 Bam Bird wooden) at
  1500px, cut from the stores' own photos. It runs inside build.py, after the photo fixes. QA: save a match card in Table view
  with a Bird & Bamboo rack (e.g. Almond, Dark Blue); rack edges and peg holes are crisp and the colour matches the rack photo.

## Nothing new
If prep finds no candidate and no stock change: no release. Write docs/status/fym-auto.json with `"nothing new"` and stop.


## No artifacts connector (scheduled sessions may start without claude-artifacts tools)
Ship anyway. Instead of the two artifact steps in step 5 and the HQ item in BLOCKED:
- copy /tmp/fymauto/page/log-<n>.json and /tmp/fymauto/page/entry.js to docs/fym/page-pending/<version>/ and commit them with the records;
- put the blocked reason (if any) in docs/status/fym-auto.json `blocked` as usual.
The rebuild sweep (it has the connector) posts every docs/fym/page-pending/<version>/ to What Went Into the App, deletes that folder, and
turns a fym-auto.json `blocked` reason into the one HQ fyi line. proof_of_run.py shows both as RED until done, so nothing waits silently.

## Table view walls batch (docs/fym/BACKS-BACKLOG-PLAN.md; added Dec 18 after batch 1 stalled 72 h with no job to run it)
After this run's own release has shipped (or there was nothing new), if config/fym-backs-exceptions.json `backlog` is not empty and the
last walls batch shipped 36 h or more ago (docs/status/fym-auto.json `walls_last`; 36 not 48, so a daily run at 02:13Z starts it before the 48 h stall alarm), run the next batch from the plan's table the same run:
1. `cp -r $W/build $W/build-prev; cp <live index> $W/build/index.html` (the index live.json names now), then
   `python3 scripts/fym/auto/backs_prep.py $W/build/index.html "<Brand>" ...` (every listing photo, album page photos for retired sets).
2. Back check: subagents with scripts/fym/auto/BACKS-CHECK-BRIEF.md, about 8 sets each, write $W/backs/decisions/<slug>.json.
3. `python3 scripts/fym/auto/backs_build.py "batch <n> (<brands>)"`, then LOOK at a contact sheet of every patch (real backs only, no faces,
   no edges; a patch far from the app's old colour: open the source photo). A doubtful patch becomes a written "none".
   Never enlarge a crop under 100 px to pass gate [177].
4. gate.sh, QA (qa.py plus Table view at 390 px and desktop with every new wall on a contact sheet), publish.py, page entry, records,
   `walls_last` in fym-auto.json. A blocked batch follows BLOCKED like any run.

## BLOCKED (say it once)
Write docs/status/fym-auto.json with the exact reason (step, command, last lines of its output). Then, only if
docs/status/fym-auto.json did not already carry the SAME reason yesterday: add ONE item to HQ (artifact 5f9eff6f-cb0b-483a-a292-78d3967a86ef)
doc hq/now array "fyi" (read it, copy an existing item's shape, write with ifVersion, change nothing else):
"Find Your Mat-ch did not update today: <reason in plain words>. Nothing is needed from you." unless the fix truly needs her (a password,
a yes for a new brand); then say exactly what, once. After the HQ item is written, set `"hq_told": true` in docs/status/fym-auto.json (proof_of_run.py shows a blocked run RED until it is). Never ask her to paste anything, never give her homework.

## Rules this job keeps (the gate checks most of them)
- Partners only (config/code-truth.json). No non-partner brand without her yes. No Mahjong Studios mats. No Splash of Color tile sets.
- Big brands (Mahjong by SI, Splash of Color, Let's Be Besties): at most 50 new per brand per release (her Nov 12/17 rule; rules.json per_release); in the app they are search-findable and
  capped at 2 in every 30 suggestions (BCX). Other brands: 6 of the first 30, never two in a row (gate [140]).
- No mini or travel sets. Racks: the shopper finishes with 1 (app behaviour, unchanged here).
- Never test a discount code in a cart. Never type a password. Never edit Squarespace or a code page from this job.
- live = site-app/live.json on fym-site-preview pointing at a pinned jsDelivr build; every file is warmed before the flip.

## The split layout (docs/fym/SPLIT-PLAN-dec18.md; steps 1-4 Dec 18-19)
- Step 1 (rankings by tile set): build.py runs builder/fym_rksplit.py: c/rk/s<i>.json + c/rk/m<b>.json; c/rk.json stays for tools.
- Step 2 (catalog by brand + search index): build.py and backs_build.py run builder/fym_dsplit.py after it: c/d/m-<brand>.json, c/d/mx.json
  (search index), c/d/{racks,order,tso,tv,setf,tilef}.json; index.html keeps what the start screen reads. `fym_dsplit.py --check <dir>`
  proves unsplit(split) is byte-identical. prep.py writes the FULL (unsplit) page to $W/build/index.html, so every step works on the
  same page form as before; tools read any page through fym_dsplit.full_html (never parse a split page's `const D=` by hand: it is
  `const D=FYMLAZY.dfull(` + the start-screen part only, and fails loudly).
- Every release also runs `python3 scripts/fym/auto/qa_slowstart.py $W/gate-new` before publish (Dec 19, split step 2 QA HOLD: a first tap on a
  slow phone froze 8.8 s while 80 catalog files loaded one by one). FAIL (> 1.5 s) = BLOCKED.
- Step 3 (size budgets): gate [179]: FAIL index.html > 1.5 MB raw, any app file > 5 MB, first screen > 2 MB gz; WARN at 70%.
  A product that would break a budget is not a reason to unsplit: it is a BLOCKED run with the [179] line.
- Step 4 (its own small home): publish.py puts the release files on branch fym-app (config/fym-home.json), one commit per release whose
  tree is only that release folder; live.json stays on fym-site-preview. setup.sh lays the fym-app folders into $FYM_FSP for the gate.

- A publish that stops at warm (jsDelivr 429/403) leaves live untouched. Resume it without re-pushing: `FYM_RESUME_A=<assets sha> FYM_RESUME_B=<index sha> python3 scripts/fym/auto/publish.py <repo>` (the shas are the 'A assets' / 'B index' lines of the stopped run). publish.py refuses a home branch that holds anything outside site-app/fym-v*/.
- builder/fym_fix_jan01/rackcolor.py (Tiffany Jan 1 2027 3:30 + 3:33pm): Peace Love Chartreuse (straight + wavy) and Red in the store's own colour, Bird & Bamboo Cream / White / Almond no longer grey: small picture, big picture and Table view. QA: open those six racks in the picker and on the table, and compare with assets/racks/card/. If the log says HER FIX NOT APPLIED, tell Main the same hour.
