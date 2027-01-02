# Proof of run, 2027-01-02 14:34 UTC

Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.

| job | output | last change | status |
|---|---|---|---|
| Daily rebuild run | docs/rebuild/STATUS.md | 13h ago | GREEN |
| Live check (code pages) | docs/status/live-check.json | 68h ago | RED (window 30h) |
| Brand Watch to HQ | docs/status/brand-watch-hq.json | 13h ago | GREEN |
| Mahj watch | docs/status/mahj-watch.json | 0h ago | GREEN |
| Partner launches status | docs/status/partner-launches.json | 0h ago | GREEN |
| Indexing ledger (Main stopgap) | docs/google/INDEXING-LEDGER.md | 17h ago | GREEN |
| Her asks list kept current | docs/HER-ASKS.md | 57h ago | GREEN |
| FYM auto release (daily) | docs/status/fym-auto.json | 3h ago | GREEN |
| Walls backlog (Table view backs) | scripts/rebuild/backs_ledger.py | 0 alarm(s) | GREEN |
| Partners vs live app | scripts/rebuild/partner_fym_live.py | 37 alarm(s) | RED (PARTNER ALARM: Miss Mahjong: 1 tiles in the store, not in FYM; owner FYM auto release (daily scheduled job, rebuild session builds it) is pa) |

Red: 2 of 10.
