# OMM page draft, Dec 27 2026: FAQ up, article last, positive-only top (LIVE: saved 10:55-10:57am Dec 27 on her 10:51am yes, requested 11:03am, read by Google 11:02:52am; put back live 7:05pm Dec 27 after the Thursday swap, 1 version from here; status fixed by the Dec 27 night desk cleanup)
Her direction Dec 27 9:03am + yes to all three at 9:14am ("show me a preview for review. Do not submit to Search Console yet").
Built from site/livepatch/omm-dec17-fresh/apply-dec24-v2.html (the live long page). draft.html = the code block.
ORDER: hero card (unchanged) > verified box (unchanged, same position) > "I've matched every..." sentence > New or restocked (short) > Why OMM is special to me > FAQ > albums > retired mats > where OMM shows up > Shop box > the article ("Is Oh My Mahjong worth the money?") > More brands.
CHANGES: (1) "New or restocked" = two lines: "MAHJMATCH takes 10% off in-stock Oh My Mahjong tiles, mats and racks." + "The latest from Oh My Mahjong: Year of the Goat tiles, Oasis tiles and the Vivienne mat. For every new and restocked item, see Brand Watch." (link /brand-watch; that page has no per-brand anchor). Seasonal lead-in, LoveShackFancy note and the long product lists removed from this section. (2) FAQ first answer ends "...including starter kits and first orders." (the "does not apply" sentence removed). (3) NEW question "Is anything excluded from the Oh My Mahjong discount code?" placed 9th, holds LoveShackFancy + sample tile packs + NMJL cards + monogramming. 13 questions; FAQ data matches. (4) "worth the money" answer says the breakdown is "below". (5) Shop box sentence: "Oh My Mahjong discount code: MAHJMATCH takes 10% off at Oh My Mahjong. A thank-you for Mahj Matchmaker readers." (no date). (6) Dates in the draft = December 27, 2026; THE SAVE SETS THE SAVE DAY in all seven places.
UNTOUCHED: headline, title, SEO description wording, the verified line, her instructor story, the 20% answer (names MONROE20 + MJTI), every other FAQ answer, the article's words.
FAQ sentence position: about word 293 of 3,117 (was about word 2,500).
SAVE RULE: four steps in one sitting (dates = save day, sitemap resubmit, indexing task, sitemap check). Nothing saved or requested until her yes on the preview.

## Dec 27, 9:53am edits (Tiffany)
- "The latest new and restocked items from Oh My Mahjong:" (Vivienne is a restock, not new).
- Her sentence added after "...nearly every page of this site.": "I have a match album for every Oh My Mahjong set ever made and continue to add to this collection monthly."
- Shop box now mirrors the top verified box exactly (check mark, code, "for 10% off, verified <date>", thank-you, button).
- Third identical box after the article, above "More brands I love" (her idea; in the preview for her to judge).
- 20% answer rewritten (opens "No."), no teacher code anywhere (her word 9:53am).
- DATES ARE NOW NINE PLACES, not seven: 3 box time tags (datetime + visible each count as one place), FAQ first answer, the two JSON-LD dates, plus the SEO description. On save: update docs/google/INDEXING-RUN.md and the OMM refresh steps to say so.

## Dec 27 10:03am: Main's pre-save review (told to Tiffany; two open proposals)
- Audit clean: 13 visible questions = 13 schema questions (only curly/straight apostrophes differ, as on live), JSON-LD parses, 9 date tokens all Dec 27, no missing anchors, no duplicate ids, tags balanced. /brand-watch 200. Slots 0 of 11 in use at 10:03am. Live page still Dec 24.
- 9:28am check (aioCloud/2026-12-27-b2): not named; page 2, 2nd result; listing snippet = live Shop box + the FAQ heading that follows it ("...Visit Oh My Mahjong. Questions about Oh My Mahjong."). AI Overview says "occasionally up to 20% off through group codes or seasonal promos" and MJTI 20%.
- Proposal 1: drop the percent tiers (15/20/25/28%) from the 20% answer; keep "No", the MJTI/MONROE20 line, 10%, and "four sales in 2026, a few days or less each, none a group or creator code". Draft has 6 "20%" vs 4 live.
- Proposal 2: put the FAQ right after "The latest" section and her story after the FAQ, so the text around the FAQ heading is code text, not the end of her story.
- Test discipline: after this save, wording frozen; the every-2-days real change = the "latest items" line only; nine dates each time.

## Dec 27 10:30am: after the deeper pass (docs/google/omm-deeper-pass-2026-12-27.md)
Applied to the draft, NOT live, each waits on her yes: (1) 20% question back to the exact original "Is there a 20% off code for Oh My Mahjong?" (Google's People-also-ask box shows that question word for word); (2) 20% answer: "No. No Facebook group or creator has a 20% Oh My Mahjong discount code." + MJTI dated facts (20% until September 2025, lowered to 10%, removed January 2026; her Dec 7 12:59am statement, publishing them needs her yes) + MONROE20 + 10% + "four sales in 2026, a few days or less each, none a group or creator code"; no percent tiers; (3) MJTI question gets the same dated facts; (4) first two FAQ answers open by default. Page now has "20%" 5 times (live 4), no 15/25/28%. Order unchanged from her approved draft. Main's "FAQ above the story" proposal withdrawn.
Fallback if she declines the MJTI dates: "That includes MJTI and MONROE20, which show up in searches and do not work: I tested MONROE20 at checkout myself, and MJTI was discontinued."

## LIVE Sun Dec 27 2026 (her yes 10:51am: "You have my yes with the MJTI dates, they are correct")
- 10:55-10:57am ET, her Chrome, Main: editor before = 70,698 chars / FNV 4132155291 (the Dec 24 long page, as expected) -> `apply-dec27.html` @1b676e1b (= draft.html), 70,245 chars / FNV 3182721831, fetched from jsDelivr at that commit, checked before and after the dispatch; Save; Exit. SEO description via page settings (GetCollectionSettings -> SaveCollectionSettings, body {collectionData:{...settings,password:'',collectionId},memberAreaData:{}}, X-CSRF-Token = crumb cookie): only the date changed (December 24 -> December 27, 2026); title, SEO title and slug read back unchanged.
- 10:58am live check, signed out (one fetch): block found whole; "December 27, 2026" x9 on the page (5 in the block + 4 head tags), "2026-12-27" x4, no other date of any kind; 3 verified boxes; sections in order; FAQ data parses, 13 questions = 13 visible, first two open; TEACHMAHJ 0, LUCKY28 0.
- 10:59am sitemap resubmitted in Search Console (Submitted Dec 27, 2026, Last read Dec 27, 2026, Success, 147 pages); sitemap lastmod for the page 2026-12-27 = dateModified.
- 11:00am indexing task fired (approved for her MacBook); 11:03am request accepted (ledger); last crawl before: Dec 26 7:37:47am.
- ROLLBACK: `site/livepatch/omm-dec17-fresh/apply-dec24-v2.html` (70,698 chars, FNV 4132155291) + SEO description date back to the save day.
- NEXT RE-DATE: `python3 scripts/omm/redate_block.py site/livepatch/omm-dec27-faq-up/apply-dec27.html <YYYY-MM-DD> <out>` (all nine places), then `python3 scripts/checks/omm_dates_live.py` after the save. swap.js (month roll) now re-dates the two lower boxes too ('lowerboxes 2 olddates 0').

