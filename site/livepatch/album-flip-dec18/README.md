# Album flip-through layout (Dec 18 2026)
Tiffany Dec 18: "Sounds good on Solara" (6:08am, phone mock-up) and "Yes to the desktop version as well" (6:10am). Her points 5, 24, 84: albums are galleries; too much text and too long a scroll on a phone.

`album-flip-layer.html` is appended to the END of an album page's code block (between the ALBUM-FLIP-DEC18 START / END comments). It changes nothing in the album's own HTML: every card, link, rack line and take stays in the page for Google.
- The card grids become a text-free gallery (3 across on a phone, 5 on desktop), each card numbered.
- Tap or click a card: phone = one card per screen, swipe sideways or use the arrows, thumbnail strip at the bottom; desktop = a shopping panel beside the gallery with Prev / Next (arrow keys work, Esc closes).
- Each card shows the mat name, maker, Shop button with the code, racks (two lines, "See all racks"), and "Why it matches" only where a take exists, closed until tapped.
- Phone: the top of the page is compact (small cover beside the title).
- "Flip through all N" button above the first grid.

Live on: /solara-mahjong-tile-matches (first, as the test). Roll out to other albums only after she has used it.
UNDO: delete the block between the two comments in the page's code block and save.
Note: Squarespace's editor and preview do not run scripts, so the old layout shows there. Check the public page.
