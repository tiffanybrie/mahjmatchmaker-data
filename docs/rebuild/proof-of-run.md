# Proof of run, 2026-12-22 18:33 UTC

Q1/Q2 here = the job's output file got a commit inside its window (git history). Q3 (is it true) = manual spot check, not yet automated.

| job | output | last change | status |
|---|---|---|---|
| Daily rebuild run | docs/rebuild/STATUS.md | 4h ago | GREEN |
| Live check (code pages) | docs/status/live-check.json | 1h ago | GREEN |
| Brand Watch to HQ | docs/status/brand-watch-hq.json | 24h ago | GREEN |
| Mahj watch | docs/status/mahj-watch.json | 4h ago | GREEN |
| Partner launches status | docs/status/partner-launches.json | 19h ago | GREEN |
| Indexing ledger (Main stopgap) | docs/google/INDEXING-LEDGER.md | 13h ago | GREEN |
| Her asks list kept current | docs/HER-ASKS.md | 23h ago | GREEN |
| FYM auto release (daily) | docs/status/fym-auto.json | 14h ago | GREEN |
| Walls backlog (Table view backs) | scripts/rebuild/backs_ledger.py | 1 alarm(s) | RED (BACKS ALARM: batch 2 (Bespoke Mahjong, Mac + Miller Mahjong, Virora Mahjong) has 48 sets with flat walls and no progress for 108h (limit 48h) |
| Partners vs live app | scripts/rebuild/partner_fym_live.py | 56 alarm(s) | RED (PARTNER ALARM: Oh My Mahjong: 1 tiles in the store, not in FYM; owner FYM auto release (daily scheduled job, rebuild session builds it) is p) |

Red: 2 of 10.
