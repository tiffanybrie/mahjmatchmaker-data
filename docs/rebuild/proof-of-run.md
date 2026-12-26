# Proof of run, 2026-12-26 18:26 UTC

Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.

| job | output | last change | status |
|---|---|---|---|
| Daily rebuild run | docs/rebuild/STATUS.md | 4h ago | GREEN |
| Live check (code pages) | docs/status/live-check.json | 1h ago | GREEN |
| Brand Watch to HQ | docs/status/brand-watch-hq.json | 28h ago | GREEN |
| Mahj watch | docs/status/mahj-watch.json | 4h ago | GREEN |
| Partner launches status | docs/status/partner-launches.json | 3h ago | GREEN |
| Indexing ledger (Main stopgap) | docs/google/INDEXING-LEDGER.md | 42h ago | GREEN |
| Her asks list kept current | docs/HER-ASKS.md | 119h ago | RED (window 72h) |
| FYM auto release (daily) | docs/status/fym-auto.json | 15h ago | GREEN |
| Walls backlog (Table view backs) | scripts/rebuild/backs_ledger.py | 0 alarm(s) | GREEN |
| Partners vs live app | scripts/rebuild/partner_fym_live.py | 1 alarm(s) | RED (PARTNER ALARM: the live partner audit could not run (codes page: no ItemList (page not read)); partners vs Find Your Mat-ch is NOT being wat) |

Red: 2 of 10.
