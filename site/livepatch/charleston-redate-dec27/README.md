# Charleston Mahjong Club code page: re-date only (Sun Dec 27 2026, about 7:18pm ET)

Why: a test Tiffany said yes to at 5:56pm ("Fine, refresh Charleston Mahjong's date"). Google's AI Overview named
MAHJMATCH for "charleston mahjong club discount code" in 25 of 25 saved checks Dec 10-15 and in 0 of 43 from
Dec 17 to Dec 27 2:31pm, while our page stayed on page 1 (4th in 33 of the 43). The page still said December 1.
Question the test answers: does a fresh date alone bring the code back where we already rank?

What changed (Main, her Chrome): ONLY the dates.
- Code block via site/livepatch/verified-merge-dec03/swap.js:
  `__swap('Charleston Mahjong Club','10% off','2026-12-27','December 27, 2026','December 27, 2026')`
  result `20827 20786 tmpl 1 faqver 2 dm 2 topfirst 1 lowerboxes 0 olddates 0`.
  Before: block-before-dec01.html (20,827 chars, FNV 629833092). After: block-after-dec27.html (20,786, FNV 888616334).
  Top box date, first FAQ answer (the short "Dec 1, 2026" became the long form and the doubled "Verified December 1,
  2026." sentence at its end went, as on every page re-dated since Dec 8), the same answer in the FAQ data, dateModified.
- SEO description (page settings): "... verified December 1, 2026 ..." -> "... verified December 27, 2026 ...".
- Title, slug and every other word: untouched. NO "New or restocked" section was added, on purpose: she has said she
  thinks that section hurt the Oh My Mahjong page (Dec 24 10:51am, Dec 26 6:36pm), and one change keeps the test clean.

Checked: reopened editor read back 20,786 / 888616334 before Save; signed-out fetch 7:21:51pm: block found whole x1,
"December 27, 2026" x7 (3 in the block + 4 head tags), "2026-12-27" x2, no December 1 anywhere, title unchanged.
Store facts read 7:14pm for the record (not put on the page): Après Ski Club Edition tiles $400 and Cabana Club
Edition tiles $425 both in stock on charlestonmahjongclub.com.

How to read the result: the 8:28pm and 9:28pm checks tonight and the Mon Dec 28 checks. Named = a fresh date is enough
where we already rank. Still not named after Google has read the page for a day = a date does not move it, and no more
Charleston edits. Rollback: paste block-before-dec01.html and put December 1 back in the description (not expected:
the Jan 1 month roll would re-date it anyway).
