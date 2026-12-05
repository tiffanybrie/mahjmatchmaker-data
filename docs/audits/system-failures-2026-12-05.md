# System failures Dec 5 2026

## Fri Dec 4 money close-out ran 14h late; screenshots not written to HQ
- Misses: 12:04am close-out fired 8:18am; Main wrote "to do" at 2:50pm and let the chain lapse; Main logged her 8:16am screenshots to the repo but not to HQ money until she asked. Mahj Squad #4303 (Dec 3) never counted.
- Fixed: money/2026-12-04 closed 34 / $1,106.55; money/2026-12-03 45 / $1,067.64.
- Mechanical fix (OVERDUE): front_door alarm when a scheduled money run is >60 min late; screenshots of amounts are written to HQ money in the same turn (no repo-only logging).

## Sweet Jojo not in Find Your Mat-ch (Tiffany 8:34am)
- Miss: 5 tile sets + 48 mats never brought in after Dec 4 onboarding.
- Why: Main never added Sweet Jojo to config/code-truth.json, so partner_coverage held every item as "no working code"; and the brand had two names (link-routes 'Sweet Jojo Designs', page 'Sweet Jojo Mahjong'), which partner_coverage could not join.
- Fix: code-truth terms/pct/aliases/page_brand added; partner_coverage.py now joins brands through code-truth aliases. Sweet Jojo now shows 53 items missing -> the coverage owner (1:47pm daily) brings them in; Main does the Boho Wildflower link swap in the same release.
- Wider: partner_coverage shows 24 of 48 partners with gaps (e.g. Miss Mahjong 4 mats, Tigre 4 mats, OMM 5 mats, My Fair 7 sets, Bespoke 7 sets, Virora 2 sets, Hip Hip 1 set + 1 mat). The daily owner runs at ~40 items/run and its last run (Dec 4) reported success, so the backlog is pace, not a stopped job; review by her decision on spare usage.
- Onboarding gate (OVERDUE): partner_checklist.py must FAIL a new partner that is on the codes page but missing from code-truth terms.

## Zero-sale brands never shown (Tiffany 8:36am)
- Miss: agreed earlier that partners with no sales show as $0; HQ "How the brands are shifting" only listed brands that sold (and dropped small movers).
- Fix (HQ v1796477807-2124): every live/approved partner with no sale in either period is listed at the bottom as "$0 → $0 · no sales in either period" (red); small movers no longer dropped. New "Brands selling by day" chart under Commission by day (same range buttons, 7-day line, red bar = under 60% of the 14 days before).
- Gate added: partner_checklist.py now fails a live partner with no confirmed code in config/code-truth.json (front door shows it). First run found two more: I Love Mahj, Fait à Main.
