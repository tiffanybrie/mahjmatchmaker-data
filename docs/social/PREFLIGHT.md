# Social pre-flight: no folder reaches HQ Social without a PASS (brief 2026-12-15)

What went wrong: the Coquette restock reel reached HQ Social with the old cover, old-style album cards ("MAHJONG SOCIAL CLUB" /
"10% OFF USE CODE" on a no-code collab), a retired mat in the Find Your Mat-ch capture ("Oh My Mahjong · retired"), headlines under
the username in the feed, and a facts-only caption.

1. Build album reels with `scripts/social/reels/album_reel.py SPEC.json` (the approved Year of the Goat reel as a template). It reads
   `registers/current-assets.json` and refuses a set with no current tall cover or with old-style album cards.
2. Run `python3 scripts/checks/social_preflight.py assets/social/<folder>`. It writes `PREFLIGHT.md` in the folder.
   A feed crop + .feedview.jpg (reel_feed_crop_check; `end_card_at` in preflight.json)   B cover = register cover / reel_cover_check
   C no old cover/card style, no retired file, no old tagline text in any reel frame (OCR 3x)   D caption: "<Brand> discount code MAHJMATCH",
   never "before you check out", matchmaker voice, no-code collabs say so   E no "retired" / "Sold out" in a Find Your Mat-ch capture.
   Needs tesseract (`brew install tesseract` on the Mac).
3. HQ Social writers: set `preflight: "assets/social/<folder>"` on the hq/social item, and only after
   `social_preflight.py --verify <folder>` prints PASS (it re-hashes every file, so a later edit voids the PASS).
   `scripts/checks/hq_data_rules.py` rule D4 FAILs any open hq/social item from the last 7 days without it (front door).
