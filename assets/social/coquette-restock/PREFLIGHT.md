# Pre-flight: assets/social/coquette-restock

Result: FAIL
Checked: 2026-12-15T19:10:39Z by scripts/checks/social_preflight.py
Files digest: 66f66492587334f3cae4bfc62d9914733b85f40ebb1572feece533612e8b7fbc
Files: 6 (2 images, 2 reels)

HQ Social writers: run `social_preflight.py --verify <folder>` and refuse the folder unless it prints PASS.

## Fails
- C coquette-restock-reel-v2-feed-safe.mp4 @5.5, 6.5, 7.5, 8.5, 9.5, 11.5, 12.5, 13.5, 14.5s: OLD-style card/cover text "SOCIAL CLUB" (current style says Find Your Mat-ch): rebuild from the register (docs/rebuild/ledger-old-style-albums.md)
- C coquette-restock-reel-v2-feed-safe.mp4 @8.5, 9.5, 10.5, 11.5, 12.5, 13.5, 14.5s: shows an album-card "% OFF USE CODE" footer but LoveShackFancy x Oh My Mahjong takes no codes
- E coquette-restock-reel-v2-feed-safe.mp4 @17.5, 18.5s: shows "Mahjong: retired": a Find Your Mat-ch capture landed on a retired or sold-out mat
- A coquette-restock-reel.mp4: feed crop FAIL: 0.5s: content above y320 (7.9% of the band): hidden under the account name in the feed | 2.5s: content above y320 (7.9% of the band): hidden under the account name in the feed | 4.5s: content above y320 (13.0% of the band): hidden under the account name in the feed
- C coquette-restock-reel.mp4 @5.5, 6.5, 7.5, 8.5, 9.5, 11.5, 12.5s: OLD-style card/cover text "SOCIAL CLUB" (current style says Find Your Mat-ch): rebuild from the register (docs/rebuild/ledger-old-style-albums.md)
- C coquette-restock-reel.mp4 @7.5, 8.5, 10.5, 11.5, 12.5, 13.5, 14.5s: shows an album-card "% OFF USE CODE" footer but LoveShackFancy x Oh My Mahjong takes no codes
- E coquette-restock-reel.mp4 @17.5, 18.5s: shows "Mahjong: retired": a Find Your Mat-ch capture landed on a retired or sold-out mat

## Checked
- set coquette (brand Oh My Mahjong, collab LoveShackFancy x Oh My Mahjong; album cards old)
- C/E 2 image(s) checked against old cover/card styles, 167 retired files and OCR
- A/C/E coquette-restock-reel-v2-feed-safe.mp4: 29 frames checked
- A/C/E coquette-restock-reel.mp4: 29 frames checked
- D caption.txt: 11 voice markers (dates, exclusive, flirt, hard to get, her, match her)
