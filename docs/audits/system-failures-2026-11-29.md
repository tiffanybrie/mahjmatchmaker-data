# System failures, Nov 29 2026

## Mat Gallery sync dry run stripped 939 rows from config/mat-gallery-extra-rows.json (commit 7ab6b1c9)
- Item fixed: rows restored from HEAD~2 plus the two Mahjong House rows.
- Why it got through: gallery_sync.py without --write rewrote the extra-rows file (dropping earlier sync rows) and I committed the working tree with it; the next gallery build showed 839 rows instead of ~1744 and was the only signal.
- Mechanical fix: gallery_sync.py dry run now writes the file back byte-for-byte as read.
- Check to add: build_v6 output row count must not fall more than 5% below the live gallery without --allow-drop (OVERDUE).

## Pause recovery (Tiffany 10:53pm: things turned off or changed during the Nov 25-29 pause must not be found a month later)
- Why it could slip: the pause list lived in one chat message; past one-shots, Black Friday wording and missed runs had no tracker.
- Mechanical fix: config/pause-recovery-2026-11.json, shown at the top of every message by front_door.py until each item is closed with proof.
