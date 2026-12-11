# docs/analytics

Reports that explain what the money and the signed-out Google code checks show for each partner brand.

## The baseline

`BRAND-CODE-PERFORMANCE-2026-12-10.md` is the **first full brand code performance report** and the **baseline** that every later weekly report compares against. It covers Oct 1 - Dec 10, 2026. For each partner brand it gives:

- orders a day and commission by month (Oct, Nov, Dec to date);
- consistency (% of days with at least one order, plus the longest stretch with no order);
- search demand (Google autocomplete + Search Console impressions, with a reliability note);
- how often MAHJMATCH is named in the signed-out AI Overview, our place in it, our regular-result position, and how many other codes compete;
- known blocked-code periods (brand sales that don't combine with MAHJMATCH) and non-equitable codes;
- a short "why hot or cold, theirs or ours" read.

## Weekly report (to be built)

Name: `BRAND-CODE-WEEKLY-YYYY-MM-DD.md` (the Monday after the week ends).

Use the same table columns as the baseline, so the two can be compared row by row. For each brand show the week's orders a day and consistency next to the baseline's December numbers. Mark each change of more than about 30% with a cause that has evidence: **theirs** (launch, restock, a sale that blocks our code, demand) or **ours** (page change, indexing, ranking, AI Overview order). Keep these rules from the baseline:

- Count Google only from signed-out checks (aioCloud, runner = scheduled task). Count Tiffany's own checks (source: tiffany) separately. Never use a signed-in check as visibility.
- A blocked or not-checked search is "not checked", never a zero.
- Leave one-off launch days out of brand averages when she says to (for example, OMM Dec 10, Year of the Goat).
- Never test a discount code in a cart to "verify" it. A stacking check during a live sale is a different job and is allowed.
- Projections follow the PACE RULE in docs/REVENUE-WATCH.md (last 7 days, never the month-to-date average).
- OMM pays 10% from Jan 1 (20% through Dec 31). Compare OMM January to the baseline by orders, not only by dollars.
