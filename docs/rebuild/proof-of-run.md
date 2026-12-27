# Proof of run, 2026-12-27 14:26 UTC

Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.

| job | output | last change | status |
|---|---|---|---|
| Daily rebuild run | docs/rebuild/STATUS.md | 13h ago | GREEN |
| Live check (code pages) | docs/status/live-check.json | 21h ago | GREEN |
| Brand Watch to HQ | docs/status/brand-watch-hq.json | 48h ago | RED (window 30h) |
| Mahj watch | docs/status/mahj-watch.json | 15h ago | GREEN |
| Partner launches status | docs/status/partner-launches.json | 15h ago | GREEN |
| Indexing ledger (Main stopgap) | docs/google/INDEXING-LEDGER.md | 62h ago | GREEN |
| Her asks list kept current | docs/HER-ASKS.md | 139h ago | RED (window 72h) |
| FYM auto release (daily) | docs/status/fym-auto.json | 11h ago | GREEN |
| Walls backlog (Table view backs) | scripts/rebuild/backs_ledger.py | 0 alarm(s) | GREEN |
| Partners vs live app | scripts/rebuild/partner_fym_live.py | 52 alarm(s) | RED (PARTNER ALARM: Oh My Mahjong: 1 tiles in the store, not in FYM; owner FYM auto release (daily scheduled job, rebuild session builds it) is p) |

Red: 3 of 10.
