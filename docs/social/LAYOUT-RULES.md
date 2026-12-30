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


## NEW SOCIAL PIECES START FROM THE BRAND SUITE (Tiffany Dec 30 2026 1:34-1:35pm, after Meet the Mat Maker round 1)
Her words: "We're like white, clean aesthetic, colorful, Roy G. Biv. That's our vibe."
1. Read docs/brand/BRAND-SUITE.md BEFORE drawing. White ground, rainbow accents. NOT navy + pink text.
2. Logo = "ribbon becomes tiles" (assets/brand/lockups-dec18/main-ribbon-becomes-tiles.png); under about 700px wide use the no-tagline cut (assets/social/mat-maker/logo-main-no-tagline.png). Never the old plain wordmark.
3. The box on a cover uses the FRETWORK corner border from our album covers (rainbow cut: assets/social/mat-maker/fretwork-frame-rainbow.png), never a plain line.
4. Mix the type on a cover (Playfair italic + Caprasimo + spaced Poppins caps), never one font for everything.
5. A match card in social comes ONLY from an album that is LIVE and finished by her. Never from a draft, a review page or a record file.
6. Any mat we feature is checked in stock on the brand's own page the same day.

## HAND-DESIGNER RULES (Tiffany Dec 30 2026 2:52pm, Oasis "She's been MAT-ched!" card: "if I were hand designing this ... This is the stuff that you do all the time")
- A label, sticker or pill attached to an object TILTS WITH THE OBJECT: same angle, same direction (the Find Your Mat-ch pill leaned left on a phone leaning right). In a builder the label is a child of the object's rotated box, never rotated on its own.
- Text is sized to the space it has. After laying a card out, grow the text (or the picture beside it) until no empty area over 8.5% of the card is left; never leave small text sitting above a hole. Gate: FILL in scripts/checks/post_layout_check.py.
- 3% buffer (at least) from every edge unless it is a true bleed (MARGIN); pictures never run into the headline (CROWDING).
- LOGO TAGLINE: never a tagline under our name that cannot be read (Tiffany Dec 30 2:58pm, "said this many times"). New builders get the logo only from scripts/lib/brand_logo.py: it hands back the no-tagline main logo unless the logo is drawn 900 px wide or more on a 1080 canvas. The old pink-box "MATCHING MAHJONG TILES, MATS & RACKS" lockup is not used on new pieces at all.
- NEW BRANDING ON EVERYTHING NEW (same message: "none of this has the new branding. I like our new branding and I want our new branding involved"): brand-suite logo, white ground, wheel colours, fretwork. No blush, no circles, no pink-box lockup.
- THE BIGGEST PILL IS NEVER THE COMMENT WORD ALONE (Tiffany Dec 30 4:08pm: "it wouldn't surprise me ... that it would look like our code is actually MATCH. Because that's what we put in a pill box in large letters ... That's not our code. That's our comment word."). Other creators' reels in Instagram's "oh my mahjong discount code" grids show their CODE on screen (Stylin Brunette's white box, 904 Mahj's graphic, Mahj Mania at the end). On every graphic and reel frame of ours: the word styled as a code (pill, box, largest caps) is MAHJMATCH, written "discount code MAHJMATCH" with the brand name in the same line; "Comment MATCH" is written as a sentence with the word Comment attached, smaller than the code, and never alone in a pill.
