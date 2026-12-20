# Oh My Mahjong code page: full review (Main, Sun Dec 20 2026 ~12:40am ET; Tiffany 12:16am: "something's off ... triple check")
Read only. Nothing on the page was changed. Sources: the live page HTML fetched twice (normal + as Googlebot smartphone), Search Console URL Inspection and Performance (her Chrome, read only), and the signed-out checker's records in HQ (aioCloud, Dec 17 to Dec 19).

## What the checks show (search "Oh My Mahjong discount code", signed out)
| When (ET) | AI Overview names MAHJMATCH | Google regular results | Mahj Matchmaker shown as a source |
|---|---|---|---|
| Dec 17 9:28am, 3:28pm | no, no | not on page 1 | no |
| Dec 17 3:39pm | page edited, re-read by Google 3:44pm | | |
| Dec 17 6:28pm to Dec 18 8:28am | yes, first | 6th | yes |
| Dec 18 3:28pm to Dec 19 12:28pm (7 checks) | yes, first | 6th | no |
| Dec 19 12:52pm | page edited (Juniper + Lotus Cove), re-read by Google | | |
| Dec 19 2:28pm to 9:28pm (6 checks) | yes first in 5, no in 1 (8:28pm; a load 40 seconds earlier said yes) | not on page 1 in all 6 | no |
So her instinct is right about the regular results: the page left page 1 between 12:28pm and 2:28pm on Dec 19, within two hours of Google re-reading it. The AI Overview still names the code first, and at 9:28pm it quoted "verified December 19, 2026", so Google has the Dec 19 version.
Search Console (data through Dec 18): this page averaged position 7.2 to 7.5 on Dec 15 to 18, 8 to 9.6 on Dec 9 to 12; 37 clicks and 1,410 impressions in 28 days. Page 1 held 8 or 9 regular results in the checks, so "6th" to "not on page 1" can be a move of a few places, not a collapse. Dec 19's number is not in Search Console yet.
Cause: not proven. The two things that are true: the drop followed a re-read, and the same thing happened in reverse on Dec 17 (a re-read put it ON page 1). The page's rank is being re-judged at each re-read.

## Clean (checked, nothing wrong)
- 200 OK; same HTML for a normal visitor and for Googlebot smartphone (276,918 bytes both); no noindex; canonical is the page itself; indexed; fetch successful.
- The verified date reads December 19, 2026 in all 7 places; schema dateModified 2026-12-19.
- No hidden text in the page body: no display:none copy, no zero-size text, no HTML comments inside the content. The one display:none is the photo zoom overlay.
- 66 internal links, all 200. 90 images, all with alt text.
- FAQ schema has the same 12 questions as the visible FAQ. Title, meta description and social tags agree with each other.
- Codes: only MAHJMATCH is offered; MONROE20 and MJTI appear only in the FAQ answers that say they do not work.

## Out of date or inconsistent (each needs her yes: it is her page's wording)
1. ALBUM COUNT AND GRID. The page says "41 match albums, one for every Oh My Mahjong tile set" (top), "My Oh My Mahjong tile set albums (41)" (heading) and "41 so far" (FAQ). The grid lists 41 albums and is missing Year of the Goat (live since Dec 10) and Oasis (live Dec 19). True count: 43. In "New or restocked", Year of the Goat has "see the matches" but Oasis does not.
2. "I also don't teach with sets that use flowers as dots. As of this writing Oh My Mahjong has made three: Nantucket, Taylor (retired) and Sunset (retired)." Oasis dots are blossoms and Oh My Mahjong describes Year of the Goat's dots as clusters of five-petal blossoms. Her call whether those count; the sentence may now be out of date.
3. SCHEMA NAME. The page's structured data calls the page "Oh My Mahjong Brand Guide" with the description "Tiffany Emery's Oh My Mahjong brand guide: why she loves the brand ...". The title and H1 say "Oh My Mahjong Discount Code ...". Google is given two different names for the page.
4. OLD DATES IN THE PAGE SOURCE. Six dated code comments from site-wide code sit in this page's HTML (and every page's): "Oct 9, 2026", "Oct 21 2026", "Nov 8 2026", "Dec 9 2026" twice, "Dec 11 2026". Not visible, and comments are normally ignored, but they are old dates on a page whose whole point is a fresh date, and the rule is no dates outside the 7 places.
5. The "Last-minute holiday shopping?" line comes off on or after Dec 26 (revert row already in docs/OVERDUE.md).

## Not checked
- Google's stored copy was not opened (View crawled page); the 9:28pm Overview quoting Dec 19 is the evidence it has the new version.
- Where exactly the page sits now (9th? 12th?): the checker reads page 1 only.
- AI Mode, Gemini and ChatGPT were not part of this review.

## APPROVED by Tiffany Dec 20 12:38am: do at the Mon Dec 21 9:30am refresh (ONE save)
1. Album count 41 -> 43 in the three places (top line, H2, FAQ "41 so far"); add Year of the Goat and Oasis tiles to the album grid (covers @8099728b / Oasis @ba1ef672, w800); add "(see the matches)" to Oasis in New or restocked.
2. Flowers-as-dots sentence: add Year of the Goat ONLY (her words: "Oasis does not have flower dots. Fine to add Year of the Goat"). Becomes: "... Oh My Mahjong has made four: Nantucket, Taylor (retired), Sunset (retired) and Year of the Goat". Nothing else in that sentence changes.
3. In the same save: swap the Beaumont and Sadie Jane grid covers to @8099728b (her cover yes 12:24am).
4. Told her 12:36am (no objection needed, not visible): JSON-LD WebPage name "Oh My Mahjong Brand Guide" -> match the title; strip dated code comments (site-wide injection). If the comments live in site-wide code injection, that is a separate site-wide change: log it, do not improvise.
