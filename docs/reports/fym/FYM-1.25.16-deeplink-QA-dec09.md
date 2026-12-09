VERDICT: SHIP

# FYM 1.25.16 deep link: independent QA (Dec 9 2026)

- Build under test: /tmp/fspw/site-app/fym-v125-16/index.html (footer reads "Find Your Mat-ch 1.25.16")
- Baseline: /tmp/base16/index.html (footer reads 1.25.15)
- The QA tester did not build this release and changed nothing in it.
- Method: served on localhost:8771 (new) and 8772 (base) with python http.server. Each load used headless Chromium (Playwright) in a fresh context with empty localStorage, waited 12-13 s, then read state with page JS. Ran at 390x844 and 1440x900. Servers were stopped at the end.
- Diff vs base: only three changes. (1) The footer version text. (2) The NOTOUR regex now also matches `set=` and `mat=`. (3) The new `/*deeplink-dec09*/` script.
- Scripts: /tmp/qa-dl-scripts/qa.py and flow.py. Raw results: /tmp/qa-dl/results.json and /tmp/qa-dl/flow.json.

| # | Check | 390x844 | 1440x900 | Evidence |
|---|---|---|---|---|
| 1 | `?set=beaumont`: slug `beaumont`, door `tiles`, Mats deck showing with a mat on the table (9 mat images loaded), no tour/offer overlay (`#coach` absent, TOUR.on false) | PASS | PASS | set-beaumont-m.png, set-beaumont-d.png |
| 2a | `?set=deco-indigo` picks `bam-bird-boutique-deco-indigo` (suffix match), Mats deck showing | PASS | PASS | set-deco-indigo-{m,d}.png |
| 2b | `?set=sadie-jane` picks `sadie-jane`, Mats deck showing | PASS | PASS | set-sadie-jane-{m,d}.png |
| 3 | `?mat=www.ohmymahjong.com/year-of-the-horse-mat`: door `mat`, S.dmat is that key, "YOUR MAT Year of the Horse" shown with a tile-set deck on it (Osler on the mat), no tour | PASS | PASS | mat-yoth-m.png, mat-yoth-d.png |
| 4 | `?set=not-a-real-set`: start screen with both door buttons, door/set null, no errors | PASS (see note) | PASS (see note) | set-notreal-{m,d}.png, tour-notreal-d.png |
| 5a | No parameter, NEW vs BASE: same start screen ("Start with tiles" / "Start with a mat"), same state, same "Want a 30-second tour?" offer on both | PASS | PASS | noparam-new-*.png, noparam-base-*.png, tour-new-d.png, tour-base-d.png |
| 5b | No parameter, NEW: Start with tiles, Pink chip (69 sets), first set (Amara), heart a mat (liked=1), "Shop + make my match card", racks (rpick=1, Racks step lit), match card made (S.made true, "It's a match!") | PASS | PASS | flow-1-mats-*, flow-1b-hearted-*, flow-2-racks-*, flow-3-card-*.png |
| 6 | Console errors and page errors on every load above (new build) | 0 | 0 | results.json, flow.json |

Control: `?set=beaumont` on BASE stays on the start screen (correct, because base has no deep link).

## Notes (not blockers)
- `?set=not-a-real-set` (or any `set=`/`mat=` value that does not resolve) suppresses the first-run tour offer, because NOTOUR matches the parameter name and not a resolved pick. On a plain no-parameter load the offer appears after 1.2 s. Otherwise the page behaves like no parameter. This is a minor difference and only affects bad links. A visitor can still tap "Take the 30-second tour".
- In this build, "Shop + make my match card" goes straight to the card with racks already picked (rpick=1). The Racks step is passed through rather than shown as a separate screen. This code is not in the diff vs base; it is the existing 1.25.16 design that already passed QA. The flow itself was only driven on the new build.
- No new console or page errors on any load, at either size. The baseline was also clean.

## Failures
None.
