# FYM 1.25.16 "fast-load" - independent QA report, round 3 final (Dec 7 2026)

**FINAL VERDICT (round 3, index @d44c13e): PASS.** D6 is fixed; every check re-run in round 3 passes. Open notes only: cold-start card latency (D3) and the first deck card settling in about 10 s at 10 Mbps, which live also does when throttled. Round 2 text below is kept as written (its verdict was PASS WITH NOTES for index @23e5fe7).

**VERDICT: PASS WITH NOTES.** Round-1 defect D1 (blank rack thumbnails) is fixed, D2 and D4 are resolved, D5 is much reduced. Rankings, cards, filters, zoom, My hearts, CDN fallback and saveData all behave like live. Remaining notes: the cold-start match card is still slower than live (D3, 2.7-10 s vs ~1 s), and a new low-severity finding (D6): idle prefetch stops for good after the shopper has browsed a colour grid and picked a set.

I did not build the page, the builder or the gate, and I changed no app file. Nothing was committed or pushed.

NEW under test (round 2): `fym-v125-16` index @23e5fe7dd1c873666449755548c07e60ed86f2c8 (chunks unchanged). Reference: LIVE `fym-v125-15` @2a08977... Own harness (`/home/claude/work/qa2/harness.html`: fetch, require `/const D=/`, inject `<base>`, `iframe.srcdoc`), headless Chrome/Playwright, CDP 10 Mbps / 40 ms / cache off, 390x844 and 1440x900. The only console error in all runs is a favicon 404 from my own local server (also on live); blocked-request tests also log my deliberate aborts.

## 1. Load numbers (10 Mbps, 40 ms, cache off)

| Metric | Live 390 | New r1 390 | New r2 390 | Live 1440 | New r1 1440 | New r2 1440 |
|---|---|---|---|---|---|---|
| Time to usable | 34.0 / 34.1 s | 2.28 / 2.13 s | **1.87 / 2.08 s** | 33.4 / 33.0 s | 2.08 / 2.09 s | **2.04 / 1.81 s** |
| Completed transfer at usable | ~35 MB | see note | **1.04 MB** (index 1.04 MB br; the 3 first-screen chunks are in flight) | ~32-36 MB | see note | **1.04 MB** |
| Completed transfer by 3 s | 6 MB (not usable yet) | see note | **1.68 MB** (index + chunks 0-2; the physical ceiling at 10 Mbps is 3.75 MB) | 6 MB | see note | **1.68 MB** |
| Requests in first 3 s | 3 | 48 | 55 / 49 | 3 | 67 / 59 | 68 / 68 |
| Requests by 10 s | 81 | 57 / 63 | 85 / 77 | 87 | 86 / 79 | 97 / 98 |

Targets: usable < 3 s met (about 1.9-2.1 s); first-screen < 2 MB met (1.04 MB at usable, 1.68 MB by 3 s).
Note on method: round 1 summed CDP `dataReceived` events, which undercounts brotli bodies (it reported 0.83 MB). In round 2 the CDP tally over-counted (5.5 MB at 1.9 s, impossible at 10 Mbps), so the figures above come from Resource Timing `transferSize` of completed requests, checked with `r2_bytes.py`. At the moment of "usable" one first-screen logo is still a placeholder; none by 3 s.
Unthrottled, idle left alone for 45 s: new usable 1.06 s (live 2.3 s), all 235 chunks + rk.json loaded, `fails:0`, about 50-55 MB in total (live about 49 MB). No total-data regression.

## 2. Re-test of the round-1 defects

| Defect | Result | Evidence |
|---|---|---|
| **D1** racks sheet thumbnails blank | **FIXED** | Tiles door > Pink > Glow Wild > Racks. 390 and 1440 at 10 Mbps: 0 on-screen unresolved after 2.1 s (390) / 2.8 s (1440). Scrolling to 25 / 50 / 75 / 100 % of the 150 items: on-screen thumbnails resolve within 0.3-2.4 s each time, off-screen ones fill as they are scrolled to (unresolved in DOM falls 34 -> 3 at 390, 25 -> 0 at 1440). Unthrottled: 0 unresolved straight away. Shots r2-02, r2-03 (r1 problem shot kept for contrast). |
| **D2** first deck card at 3 s after Pink > Glow Wild | **RESOLVED (not worse than live)** | Round 1 settled at 15-19 s. Round 2 settles at about 8-9 s (390) / 8 s (1440). Diagnosis: the missing parts at 1.5-8 s are not chunks; the app itself downloads `v72/mc/96/94/98.webp` (3.1 + 2.5 + 2.5 MB = 8 MB) for Glow Wild, which takes about 7 s at 10 Mbps. The live page shows the same 26 % (390) / 12.6 % (1440) incomplete card until about 10 s when throttled (after its 34 s load). Tile grid on-screen photos now fill in about 2.4 s after a chip tap (r1 about 5.3 s); off-screen photos load when scrolled. Shot r2-04. |
| **D3** card with late photos | **IMPROVED, still slower than live (NOTE)** | Worst case (`__FYMNOIDLE`, last tile set, card made about 12 s after load): table card 10.4 s (390) / 10.2 s (1440), r1 14.7 / 8.0 s. Normal flows with idle on: 5.9 s / 6.2 s tiles door, 2.7 s / 2.7 s mat door; 0.6-0.8 s on an unthrottled line. Live about 1 s. Subsequent views 0.0-0.9 s. All pixels correct. |
| **D4** synchronous rankings freeze | **RESOLVED** | rk.json blocked on the CDN (raw fallback) or delayed 6 s: picking a set takes 2.7-2.9 s (r1: 11 s), `syncRank:0`, deck order identical to live, no error. |
| **D5** saveData demand-loading | **MUCH REDUCED** | `saveData=true`: idle prefetch off (3 chunks after 22 s, rk.json fetched by design). Opening the Pink grid and picking a set now loads 16-17 chunks (about 3.5 MB; r1: 44, about 9 MB). |

## 3. Regression checks (new vs live, same clicks)

| Check | 390 | 1440 | Evidence |
|---|---|---|---|
| Both doors (tiles door and mat door: pick set/mat, swipe, racks, make card) | PASS | PASS | Flows complete; 0 visible placeholders / broken images at every step; the match card is drawn with no beige placeholder or missing rack/tile/mat. |
| Rankings identical to live | PASS | not run | Tile door: 5 tile sets x 14 mats, idle and no-idle; Blue chip: 2 sets x 14; mat door: 3 mats x 12 tile sets: all lists identical. |
| Colour filters (tiles chips: Pink, Blue, Green, toggle, clear; mat chips: Pink, + Add a color, Blue = AND, remove, clear) | PASS | PASS | All tile/mat id lists and chip states equal to live; screenshots at most 0.33 % different. |
| Zoom + / -, drag past photo edge, release, drag left, lightbox | PASS | PASS | After the initial settle: 0.0 % diff at zoom, release and lightbox; drag frames 0.0-0.55 %. (Frame at 12 s after pick: 3.9 % / 0.7 %; r1: 21 % / 13 %.) |
| My hearts | PASS | PASS | Same 4 hearted mats and same panel text as live. |
| Share card with late photos, pixel compare with live | PASS | PASS | 7 views (Table, Aerial, Close up, Phone, Post 4:5, Pin 2:3, Sticker) x 2 viewports: all 0.000 % different, same dimensions (2160x3840 / 2160x2700 / 2000x3000 / 2160x4020). Tiles-door card at 390 once showed 0.15 % (sub-pixel text shift); a second run was 0.0 % and the live page itself differs from its own earlier run by the same 0.15 %, so this is render jitter, not a build difference. Save image/Share downloads the PNG. |
| CDN-blocked fallback | PASS | PASS | 52-54 requests fall back to raw.githubusercontent.com, usable 2.6-2.75 s, photos show, deck identical to live, `fails:0`. |
| saveData | PASS | PASS | See D5. |
| Normal connection, idle on, 30 s, both doors | PASS (with D6) | PASS (with D6) | No console errors; 0 visible placeholders; racks sheet re-opened after 30 s: 0 visible placeholders; card 0.6-0.8 s. |

## 4. Remaining findings

- **D3 (NOTE)**: cold-start card is 2.7-10 s at 10 Mbps vs about 1 s on live (photos arrive on demand). Output is correct.
- **D6 (LOW-MEDIUM, new)**: after browsing a colour grid and then picking a set, idle prefetch stops for good. Repro: unthrottled, idle on, tiles door > Pink > tap Glow Wild, then watch `FYMLAZY.stats()`: `loaded` stays at 46 (of 235) and `inflight` at 16 for 80 s, whereas an untouched page reaches 235 in about 20 s. Probable cause (from the runtime source): grid photos the shopper has left are dropped from the queue but stay in the pending table, so the idle prefetch step sees `dem>0` and never runs. User impact is low because on-screen photos are loaded on demand (0 visible placeholders in any test), but "all photos eventually load" is no longer true after browsing, and later screens rely on demand loading.
- Cosmetic: the diff between runs in blind-click tests (My hearts) only appeared when 4 browsers ran in parallel, not alone (round-1 artefact).
- Not tested: real devices / Safari, the Squarespace block, sign-in, the Table view modal (not reachable), native share sheet (headless downloads instead). Failure-path tests 6a/6b/6c ran at 390 (6a and 6c also at 1440).

## 4b. Round 3 confirmation (index @d44c13e6e6482c9c2b0b48a625f1a637469316d7; runtime change only)

| Check | Result |
|---|---|
| **D6** browse Pink grid, pick Glow Wild, unthrottled | **FIXED.** `loaded` 65 at pick, 220 at +5 s, **235/235 at +10 s**, pending 0, `fails:0` (r2: stuck at 46 for 80 s). |
| Usable time, 10 Mbps / 40 ms | 390: 1.94 / 1.84 s; 1440: 1.95 s (and 2.48 s in a byte-measurement run). Resource Timing transfer: **1.04 MB at usable, 1.68 MB by 3 s** (both viewports). Requests in first 3 s 49-68, by 10 s 78-98. Live: 33-34 s. |
| **D1** rack thumbnails | PASS: 0 on-screen unresolved after 2.1 s (390) / 2.8 s (1440) at 10 Mbps; on-screen ones resolve within 0.3 s of each scroll step; off-screen fill on scroll. |
| **D2** first deck card (Pink > Glow Wild at 3 s, 10 Mbps) | PASS, same as r2: settles in about 9-10 s (390) / about 10 s (1440) (r1 15-19 s). The remaining wait is the app's own 8 MB `mc/*.webp`; live throttled shows the same incomplete card until about 10 s. |
| Late-photo share card vs live | PASS. Tiles door (390), `__FYMNOIDLE`, last tile set, 7 views: all **0.000 %** vs live; mat door card (390) **0.000 %**; tiles door card (1440) **0.000 %**. Card time cold 9.7 s (390 table), normal flow 3.4-6.2 s (D3 note unchanged). |
| Rankings identical to live | PASS: 5 tile sets x 14 mats (tile ids 65, 349, 165, 106, 205), all identical. |
| CDN-blocked fallback | PASS: 55 (390) / 57 (1440) raw.githubusercontent requests, usable 2.9-3.0 s throttled, `fails:0`, deck identical to live, 0 visible placeholders. |

Round 3 was a confirmation run only; colour filters, zoom, My hearts, saveData and the 30 s run were not repeated (runtime change was limited to the request queue).

## 5. Round 1 (index @03581b7), kept for the record

Verdict then: FAIL. Findings: **D1 HIGH** rack thumbnails stayed blank forever (a `.tvhint` element mutated about 40 times per second and starved the debounced swap; `FYMLAZY.swap()` by hand fixed them); **D2 HIGH** first deck card incomplete for 6-17 s (grid demand-loaded every tile's chunk); **D3** slow cold card (4.5-15 s); **D4** synchronous rankings XHR froze the page about 11 s; **D5** saveData still pulled about 9 MB. Round 1 also measured usable 2.1-2.3 s, rankings/cards/filters/zoom identical to live, fallback and saveData working. Round-1 problem screenshot: `fastload-qa-shots/r1-D1-racks-sheet-blank-placeholders-1440.png`.

## 6. Screenshots (`fastload-qa-shots/`)
r1-D1 (round-1 defect) | r2-01 new at usable (390) | r2-02 racks sheet resolved (1440, 10 Mbps) | r2-03 racks sheet after scrolling (390) | r2-04 tile grid 2 s after a chip tap | r2-05 My hearts | r2-06 CDN-blocked fallback | r2-07 saveData | r2-08 zoom | r2-09 card (tiles door) | r2-10 card from late photos (sticker format).

I did not build the page. Independent QA only; nothing was fixed or committed.
