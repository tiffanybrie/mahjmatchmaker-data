# System failures, Nov 29 2026

## Mat Gallery sync dry run stripped 939 rows from config/mat-gallery-extra-rows.json (commit 7ab6b1c9)
- Item fixed: rows restored from HEAD~2 plus the two Mahjong House rows.
- Why it got through: gallery_sync.py without --write rewrote the extra-rows file (dropping earlier sync rows) and I committed the working tree with it; the next gallery build showed 839 rows instead of ~1744 and was the only signal.
- Mechanical fix: gallery_sync.py dry run now writes the file back byte-for-byte as read.
- Check to add: build_v6 output row count must not fall more than 5% below the live gallery without --allow-drop (OVERDUE).

## Pause recovery (Tiffany 10:53pm: things turned off or changed during the Nov 25-29 pause must not be found a month later)
- Why it could slip: the pause list lived in one chat message; past one-shots, Black Friday wording and missed runs had no tracker.
- Mechanical fix: config/pause-recovery-2026-11.json, shown at the top of every message by front_door.py until each item is closed with proof.

## Starling + Lily in Find Your Mat-ch but not in the Mat Gallery (Tiffany 10:56pm)
- Fixed: Mat Gallery v13 live 11:45pm with both (FYM 1.23.3).
- Why: those two mats carry their photo INLINE in the app (MC["m/99000x.webp"]), not in a photo pack; builder/fym_fix_nov06/fym_photos.py only read packs, so gallery_sync skipped them as "no FYM photo" and printed only a count.
- Mechanical fix: fym_photos.py reads inline photos; gallery_sync.py now FAILS (exit 3) and names every FYM mat it can't bring into the gallery.
