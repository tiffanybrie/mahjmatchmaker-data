# Proof of run, 2026-12-25 01:26 UTC

Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.

| job | output | last change | status |
|---|---|---|---|
| Daily rebuild run | docs/rebuild/STATUS.md | 7h ago | GREEN |
| Live check (code pages) | docs/status/live-check.json | 8h ago | GREEN |
| Brand Watch to HQ | docs/status/brand-watch-hq.json | 35h ago | RED (window 30h) |
| Mahj watch | docs/status/mahj-watch.json | 2h ago | GREEN |
| Partner launches status | docs/status/partner-launches.json | 2h ago | GREEN |
| Indexing ledger (Main stopgap) | docs/google/INDEXING-LEDGER.md | 1h ago | GREEN |
| Her asks list kept current | docs/HER-ASKS.md | 78h ago | RED (window 72h) |
| FYM auto release (daily) | docs/status/fym-auto.json | 21h ago | GREEN |
| Walls backlog (Table view backs) | scripts/rebuild/backs_ledger.py | 1 alarm(s) | RED (BACKS ALARM: batch 3 (Bird & Bamboo) has 2 sets with flat walls and no progress for 48h (limit 48h). Owner: rebuild session. Next: cut patch) |
| Partners vs live app | scripts/rebuild/partner_fym_live.py | 1 alarm(s) | RED (PARTNER ALARM: the live partner audit could not run (codes page: no ItemList (page not read)); partners vs Find Your Mat-ch is NOT being wat) |

Red: 4 of 10.
