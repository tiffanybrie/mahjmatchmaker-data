# System failures Dec 1 2026
- LEMONDROP CODE PAGE SAT 6 DAYS (approved Nov 25, live Dec 1 12:58am). Why: (1) Duet's inbox watch was paused Nov 25-29 so nobody saw the yes; (2) Nov 30 Main found it and wrote "NEXT: Duet builds" in the pipeline with no hand-off and no time; (3) the NEW BRAND alarm existed but sat at line 40 of a 358-line front door (every later check prepended above it); (4) the floor check guessed the URL from the brand name, so it would never have cleared on a page with a different slug. Fix: front_door.py puts it at line 1 with the order; may_i_stop.py refuses to end a turn while any approved brand lacks a live page/row; slug field in partners-pipeline.json; CLAUDE.md rule: the turn that sees the yes builds and publishes.
- CODES PAGE ROWS INVISIBLE (Dec 1 12:58am-1:35am): Lemondrop + Bird Bam Tiles were added only to the at-a-glance list, ItemList schema and counts, not the visible brand sections. Why: the floor check passed on the brand NAME appearing anywhere on the page. Fix: new_brand_floor.py requires the visible 'See the full <brand> discount code guide' link and flags any glance-list brand missing its section.

## Tile backs in Find Your Mat-ch Table view (Tiffany Dec 1 11:16am)
- Miss: many walls show a flat measured colour where the real back has a pattern, logo, insignia, texture or gloss; some measured from blank tile FACES; one tall/skinny tile shape for every brand.
- Why the system let it through: the wall builder measured a dominant colour from the FYM tile photo (often blanks) and gate [56]/tableview_back_check only checked that a colour existed, not that it came from a real back cut that was looked at.
- Mechanical fix (in progress, ships with backs round 2): back source must be a cut file (assets/tiles/backs/<set>/*.png) recorded with photo URL + "looked at" in config; tableview_back_check FAILS a visible wall that is a flat fill for a set flagged pattern/logo/texture, or whose source photo is tagged blank-face; per-brand tile aspect in config; flat sets get real-photo cuts too.

## Beaumont round 2: Larkspur racks wrong, and rack calls she had already made were re-picked (Tiffany 12:08pm)
- Item: Larkspur card showed B&B Avocado + Peony; her Oct 13 approval (26 live cards) is B&B Lime Green + Miss Mahjong Cornflower Blue Scalloped. Cognac, Hawthorne, Scarlett, Heron Landing got auto picks (Carrot for a natural tone).
- Why it got through: scripts/albumcard/specs/beaumont_build.py read only config/mat-rack-memory.json, not the older registry config/mat-racks-picks.json; the colour picker had no ban on Carrot for tan/wood areas.
- Mechanical fix: the builder now merges mat-racks-picks.json into the memory, resolves "pick:<family>" directions from the mat photo, and swaps any Carrot to PLM Oak. Her 31 calls are in mat-rack-memory.json so they follow the mat in every future album.

## Beaumont round 3 page opened in her ROUND-1 order (Tiffany 12:19-12:20pm: "this has happened with every single album where I have to do the double work")
- Item: her round-2 order (saved 2:24am, OMM up front, Elysium #10) was restored into the review db at 12:22pm (version 334); she reloaded.
- Why: a new round seeds its order from the card manifest (review_template fresh()); the Beaumont cards were rebuilt in the round-1 order, so the page opened in it. Nothing compared the manifest with her last saved order.
- Mechanical fix: scripts/albumreview/build_review.py now REFUSES when the manifest order differs from the last round's saved order (tested: it refuses the current Beaumont manifest at #2, Hawthorne vs Elysium).
- 2026-12-01 Rule (Nov 23 'no link in bio' kept slipping into album grids/reels): scripts/social/albumgrid build.py + reel.py now print 'Comment ALBUM to see all N'.
- 2026-12-01 Reel cover gate false-FAILed holiday covers whose real photo is plain (white table / dark plaid): fix = config/reel-cover-ok.json, written by the TALL=1 generator with its source photo; the gate prints the reason instead of failing.

## 12 Days: stale album counts + repeated song suggestions (Dec 1, caught by Main before she posted)
- Miss: Days 1-4 said "see all 26/33/23/26"; the live holiday page has 29/36/24/27. Day 4 and 5 song suggestions repeated Day 1/2 songs (Run Rudolph Run, Holly Jolly Christmas, Santa Baby).
- Why: counts came from the Nov 18 grid spec (assets/social/holiday-album-grids/spec.json), never re-read from the live page; each day was hand-run from six scripts; song suggestions were not logged.
- Mechanical fix: scripts/social/twelve_days/live_counts.py (reads the live page, --write updates the spec); reel.py now REFUSES a count that differs from live; scripts/social/twelve_days/build_day.py builds a whole day in one command (live counts first). Suggested songs per day are logged in docs/social/songs-used.md.
- Days 1-4 rebuilt with live counts; HQ posts updated.

## HQ drifted sideways on her phone (Dec 1 7:42pm, Tiffany: "can't click the money tab... when I try to scroll, it moves")
- Fix: HQ v1796172192 adds page-wide guards: html/body overflow-x:clip, tab panels minmax(0,1fr), overflow-wrap:anywhere in every card (long URLs/words wrap), media max-width 100%. Any future card content can no longer make the page wider than the screen.
- Why it got through: the layout had no width guard, so one long unbroken string in data (URLs in post notes / brain lines) widened the whole page. Not testable from the cloud tonight (Chrome not connected); she checks on reload.
