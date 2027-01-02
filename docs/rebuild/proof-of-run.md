# Proof of run, 2027-01-02 18:28 UTC

Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.

| job | output | last change | status |
|---|---|---|---|
| Daily rebuild run | docs/rebuild/STATUS.md | 4h ago | GREEN |
| Live check (code pages) | docs/status/live-check.json | 1h ago | GREEN |
| Brand Watch to HQ | docs/status/brand-watch-hq.json | 17h ago | GREEN |
| Mahj watch | docs/status/mahj-watch.json | 4h ago | GREEN |
| Partner launches status | docs/status/partner-launches.json | 4h ago | GREEN |
| Indexing ledger (Main stopgap) | docs/google/INDEXING-LEDGER.md | 21h ago | GREEN |
| Her asks list kept current | docs/HER-ASKS.md | 61h ago | GREEN |
| FYM auto release (daily) | docs/status/fym-auto.json | 7h ago | GREEN |
| Walls backlog (Table view backs) | scripts/rebuild/backs_ledger.py | 0 alarm(s) | GREEN |
| Partners vs live app | scripts/rebuild/partner_fym_live.py | 37 alarm(s) | RED (PARTNER ALARM: Miss Mahjong: 1 tiles in the store, not in FYM; owner FYM auto release (daily scheduled job, rebuild session builds it) is pa) |

Red: 1 of 10.
