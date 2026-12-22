# Dating-profile slider v2 + Oasis carousel (Tiffany Dec 22 2026 1:00am)
Her words: the profile images must be on every album page ("otherwise they just go away"); the slider is too small to read
("get that image a whole lot bigger"); "not immediately apparent that this is a slider".
- `slider-layer.html`: CSS + script appended to the END of an album page's code block. Cards become min(86vw, 560px) wide
  (was min(78vw, 360px)), a visible scroll bar, and a "‹ Swipe through · 1 of N ›" row with arrow buttons. It upgrades the
  existing `#dating-profile .mm3-car` in place (Deco Indigo/Lagoon/Mulberry grids become the same slider). Tested on Beaumont
  at 390 and 1280 wide, 0 page errors.
- `oasis-carousel-section.html`: the Oasis section (11 cards, her Dec 20 wording), inserted before `<section id="mat-matches"` (Oasis has no top-omm-matches section).
APPLY (needs her Chrome): for each page, open the code block, append the layer if `mm3 profile slider v2` is not in it, Save,
curl-check. Pages: oasis (section + layer), year-of-the-goat, beaumont, juniper, sadie-jane, deco-indigo, deco-lagoon, deco-mulberry.
Then each page goes on the indexing waiting list (album pages: no dates).
