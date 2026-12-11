# Layout rules for every graphic (posts, carousels, stories, reels, Pinterest)
Tiffany, Dec 11 2026 12:01am (a graphic designer; these are the mistakes she keeps correcting). These are CHECKED BY CODE before anything reaches her (scripts/social/layout_lint.py), not just read.

## 1. Margins ("bleed"), stories and reels (1080x1920)
- Work in the MIDDLE 80%: keep only ~10% off the top (y < 192) and ~10% off the bottom (y > 1728) clear, plus the right-side button strip on reels (x > 960, y 1100-1700). That is all. The official "safe zone" templates are far too conservative: text in the top and lower thirds is normal and legible.
- Headline starts near the top of the usable area (y ~190-260), NOT at y 300+ with a big empty colour block above it.
- The focal image sits in the UPPER-MIDDLE, right under the headline. Never push the image toward the bottom; never leave a band of empty colour at the top.
- Feed posts (1080x1350 / 1080x1080): side and top/bottom margins ~5-7% (54-80px); no extra "buffer".

## 2. Type
- NEVER break a line that fits on one line. Use the full available width first.
- NO ORPHANS: the last line of any text block has at least 2 words (or about 1/3 of the line width). Re-wrap or adjust size, never leave one word alone.
- No fake two-column layouts: a text block never takes half the width while the other half is empty space.
- One alignment per text block (no "swipe to" right-aligned with "meet her" left-aligned).
- Text never closer to an edge than the margins above, never crowding an image.

## 3. Copy volume
- One idea per card. Do not stack text on text or repeat the same claim on a card (or on the next card). If it needs a paragraph, it belongs in the caption.
- Pinterest/social headers: short, one line where possible.

## 4. Space
- No dead bands of empty colour (top, bottom or side). Fill the frame with the content or scale the content up.
- Even spacing between elements; equal side margins.

## 5. Before sending her anything
Run the lint, then look at every frame at full size yourself. Lint failures or a visible rule break = fix first. Her review is for taste, not for these.
