# System failures, Nov 29 2026

## Mat Gallery sync dry run stripped 939 rows from config/mat-gallery-extra-rows.json (commit 7ab6b1c9)
- Item fixed: rows restored from HEAD~2 plus the two Mahjong House rows.
- Why it got through: gallery_sync.py without --write rewrote the extra-rows file (dropping earlier sync rows) and I committed the working tree with it; the next gallery build showed 839 rows instead of ~1744 and was the only signal.
- Mechanical fix: gallery_sync.py dry run now writes the file back byte-for-byte as read.
- Check to add: build_v6 output row count must not fall more than 5% below the live gallery without --allow-drop (OVERDUE).
