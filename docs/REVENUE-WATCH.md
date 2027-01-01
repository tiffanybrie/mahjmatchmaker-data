# REVENUE WATCH: every brand's sales, every day (Tiffany Nov 4 2026, STANDING)

Her words (Nov 4 ~2pm): "You've got to look at brands' sales performance as well - that CANNOT be ignored...
I can't be the brain here... YOU have to be that brain." "We were winning on codes across a handful of key
brands. So if one of those brands falls off, it's a really big deal."

## Why this exists (what went wrong)
- Oct 31 the report SAW Mahj Mood go 3 orders → 0 while Google still named MAHJMATCH, wrote "check GoAffPro at
  tonight's close-out", and nobody did. No alert reached her. She found it herself Nov 4.
- The only sales alarm compared yesterday to the 7-day average. A falling week drags the average down with it,
  so a 51% weekly drop (148 orders / $3,388 → 84 / $1,661) never tripped it.
- "Our code shows in Google" was treated as "fine". It isn't: code named + sales gone = something ELSE is wrong.

## DAY ALARM is now real code (Nov 12 2026)
Mon Nov 9 closed at $94 / 7 orders vs $224 / 12 the Monday before and nothing fired: the "<60% of the same weekday
last week" alarm below was written here but never coded, and the day sat partial with '?' amounts. brand_watch.py now
prints `DAY ALARM:` for the end day by ORDERS and dollars (unknown amounts can't hide it; holidays skip / compare two
weeks back). Any DAY ALARM goes to her the same day with the likely cause, like a brand alarm.

## The daily check (morning report runs it; any chat can run it)
1. Export HQ money docs: ArtifactData list collection `money` out_dir `<tmp>`; then
   `python3 scripts/money/brand_watch.py <tmp> --date <yesterday>`.
2. TOTAL alarms: 7-day commission < 80% of the week before, < 80% of the 4-week weekly average,
   or < 60% of the best week. Compare WEEKS, not yesterday vs a sliding average.
3. BRAND alarms (any one): orders this week < 50% of its 4-week weekly rate (brands averaging ≥2/week);
   < 50% of last week (≥3 last week); no order for ≥ max(3, 2.5× its normal gap) days;
   commission < 50% of its weekly baseline (≥$40/week) or of last week (≥$60).
4. EVERY brand alarm gets an investigation the same day, written as "<brand>: down X%. Likely because ___.
   Checked: ___. Doing: ___." Never just "code is populating". Checklist, in order:
   a. DATA FIRST: is the drop real or a reading gap? Only TWO dashboards are ever read: GoAffPro and the
      UpPromote Marketplace (Tiffany Nov 8 1:17pm; never try a brand's own dashboard/portal). Every other brand's
      orders come from order emails: logged on the money tab with amount "?" so she screenshots them (Nov 8 1:20pm).
      Brands with "?" amounts are compared by ORDER COUNT. No email and no dashboard row = "unknown", not "zero".
   b. GOOGLE: AI answer still names MAHJMATCH? which other code does it show now? our organic position;
      page last crawled; Search Console clicks for "<brand> discount code" this week vs last.
   c. CODE: still applies at checkout (cart test, never check out); same % as our page says.
   d. THE BRAND ITSELF: own sale/friends-and-family code (site banner, IG posts + stories, email),
      a launch that ended, best-sellers or the hot drop SOLD OUT (products.json `available`), preorder-only,
      shipping cutoff, site down, price change.
   e. ATTRIBUTION: affiliate account still approved; code still assigned; ref link works; GoAffPro "Hide zero
      earnings" hides zero stores; payout method (store credit vs PayPal).
   f. OUR SIDE: page edits/indexing on our brand page in the last 10 days; hub changes; FYM shop links.
   g. SEASON/TIMING: launch-week spike fading, weekday pattern, holiday shipping cutoffs.
      HOLIDAYS ARE LOW DAYS (Tiffany Nov 9 2026: "the Saturday before was Halloween, so holidays often are not
      big shopping days because people are doing things with their families"). When either side of a
      comparison (same weekday last week, week vs week) contains a family holiday, say so next to the number
      and don't treat the gap as a real gain or drop: "Sat 15 orders vs 7 on Halloween (holiday, low day)".
      The "<60% of the same weekday last week" alarm does NOT fire when today is a holiday, and a jump vs
      a holiday isn't news; compare with the weekday two weeks back instead. Family holidays: Halloween,
      Thanksgiving (Thu Nov 26 2026), Christmas Eve + Day, New Year's Eve + Day, Easter, Mother's Day,
      Father's Day, July 4, Memorial Day + Labor Day weekends. The OPPOSITE: Black Friday through
      Cyber Monday (Nov 27-30 2026) are BIG days, so expect a spike there and a lower week after.
5. Alarm → HQ needs doc `alert-revenue-<brand>-<date>` (red, top of NOW) + push/message to Tiffany:
   what dropped, likely cause, what Claude already did, one yes/no if something needs her.
6. Log in the daily seo doc (`brandWatch` field) and docs/reports/google-revenue/<date>.md.

## Data coverage gaps (fix these, they hide drops)
- Many UpPromote brands sit under tiffanybrie@ dashboards that only get read from her screenshots
  (The Mahjong Co., Bam Bird, OMM, My Fair, Mahj Squad, Middle & Main). Until they move to the Marketplace,
  each daily run reads tiffanybrie@ in Chrome (/u/1) and lists brands with no reading.
- Find Your Mat-ch shoppers: in-app shop-click counting goes live once the tracking script is deployed
  (docs/ANSWERS Nov 4). Then FYM clicks per brand sit next to orders per brand.

## Nov 4 baseline (first run, through Nov 3)
7-day 84 orders / $1,661 vs 148 / $3,388 the week before (49%) and best week. Brand alarms: Bam Bird (4 vs 21),
Mahjong Row ($227 vs $835: FAMILY20 friends-and-family sale through Nov 1), The Mahjong Co. (0, 7 days),
Peace Love (2 vs 12), Mahj Mood (3 vs 9; 0 since Oct 28; White Acrylic Racks launched Oct 25 now SOLD OUT,
plus Chocolate Brown racks, Sleigh All Day mat, Amethyst Luxe racks), Britt Mills (0, 7 days; AI answer
doesn't name us), Miss Mahjong (4 vs 9), Mahj Squad (1 vs 4).

## AI MODE TOO (Tiffany Nov 6 2026 ~1am: "brands we're showing up for in both AI and AI overview... none... only one")
The morning report checks BOTH for every brand: AI Overview (normal results) AND AI Mode (same query + `&udm=50`). Record per brand: overview named/cited, aiMode named/cited, and report four lists: BOTH / OVERVIEW ONLY / AI MODE ONLY / NEITHER. AI Mode in her signed-in Chrome is personalized: click "Try without personalization" when shown. First full read: docs/reports/ai-mode/2026-11-06.md.

## PACE RULE (Tiffany Nov 12 11:18pm, after Claude said "on track for \$9,000, ahead of October" from the month average)
Any month projection = last 7 finished days x days left + month to date, stated with the 7-day average. Never project from the month-to-date average (launch days inflate it). Never say "on track"/"ahead" unless the 7-day pace says so.

## Dec 2 2026, 4:35pm ET: GoAffPro decline (Tiffany asked Dec 2 ~10:50am)
Read from the GoAffPro dashboard API in her Chrome (aggregate per week + order feed, 184 orders since Jan 1).
- CLICKS ARE UP, ORDERS ARE DOWN. All GoAffPro stores, weekly clicks: Oct 19 99, Oct 26 143, Nov 2 145, Nov 9 130, Nov 16 177, Nov 23 224 (BF week). Orders did not follow.
  - Miss Mahjong: 28 clicks / 11 orders (Oct 19 wk) -> 42/8 -> 36/5 -> 35/7 -> 35/9 -> 43/3 (BF wk) -> 9/0 (Nov 30-Dec 2).
  - Peace Love: 25/11 -> 16/4 -> 37/2 -> 31/1 -> 44/4 -> 63/2 -> 14/0.
- HOW GOAFFPRO ORDERS ARRIVE: about 85% of Miss + Peace Love orders carry NO referral visit (no affiliate_id/referrer in conversion_details): they are credited because the shopper typed MAHJMATCH, not because they clicked our link. So these sales depend on shoppers using the code at checkout.
- TRACKING IS FINE: GoAffPro loader.js is live on missmahjong.com and peacelovemahjong.com (checked Dec 2), our code pages link with ?ref=mahjmatch / ?ref=Mahjmatch, and visits register. Both stores also carry a ShopMy script (Miss is a ShopMy merchant since Nov 8; Peace Love is not, per Nov 8 check: re-check).
- LIKELY CAUSE: Black Friday/Cyber week sitewide sales and bundles (Miss BF bundles to Dec 2, Peace Love BF) where MAHJMATCH likely doesn't stack, so code-typing shoppers skip our code and the sale isn't credited. The longer slide (Peace Love from early Nov, Miss from mid Nov) is NOT explained by BF: it needs the signed-out Google check of what AI Overview shows for "Miss Mahjong discount code" / "Peace Love Mahjong discount code" (Duet's daily checks; Main to compare: is another code being quoted?).
- NEXT: (1) Thu Dec 3, after their sales end, watch whether code orders return. (2) Main reads aioCloud rows for Miss + Peace Love for Nov 1-Dec 2 and writes a 'Main review' line in 00p. (3) Brand Watch stacking check next time either runs a sale (allowed during a live sale).
- 4:45pm ADDENDUM (aioCloud 2026-12-02-b1, signed-out cloud check 11:21-11:38am ET):
  - Miss Mahjong: AI Overview opening sentence pushes MJTI / MAHJONGWITHKATIE for **20% off** and CHARLOTTEMAHJONG for 15%; MAHJMATCH is 4th, under "More codes to try (10% off)", on both "promo code" and "coupon code". Our page is cited.
  - Peace Love: opening sentence names TLCMAHJ, TLCMAHJ10, PPMJ, MJTARA, BOOKANDACHAI, MJTI; MAHJMATCH is 7th. Our page cited, regular results position 6.
  - Compare: brands where MAHJMATCH leads the opening sentence (Mini Mahjer, Mahj Mood, Hip Hip, Anders Ruff, My Fair, Bam Bird) are the ones still selling.
  - So the slide is mostly Google: shoppers take the first or bigger code the AI Overview gives. A 20% creator code will always beat our 10% in the opening line. Ideas for Tiffany (her call): ask Miss Mahjong / Peace Love for a higher MAHJMATCH rate or an exclusive, or accept these two as smaller earners.
- 8:55pm CODE CHECK (Tiffany 8:48pm: "find out if those codes are actually valid"): Miss Mahjong, in her Chrome, empty cart + one $425 tile set, Shopify cart API (discount_codes.applicable), fake code ZZFAKE123 correctly refused, cart emptied after. ALL 17 codes the AI Overview lists are VALID and ALL give exactly 10% ($42.50 of $425): MJTI, MAHJONGWITHKATIE, CHARLOTTEMAHJONG, MAHJMATCH, COASTAL, STYLIN10, MAJMOM, MOCKINGBIRD10, MISSYMAHJONG, MERRYGO, MWM10, TARABAUER, MAHJONGWITHLO, DEVINEMAHJONG, BRITTANYCRNA, MLN10, CHARMED, HML. So the Overview's "20% off" (MJTI, MAHJONGWITHKATIE) and "15% off" (CHARLOTTEMAHJONG) are WRONG: nobody has a bigger Miss Mahjong code than us. The loss is ORDER (they're named first), not size.
- Peace Love: NOT checked: her own Chrome has items in her Peace Love cart, so testing would have touched her cart. Needs her OK or an empty cart.
- 9:00pm PEACE LOVE CODE CHECK (Tiffany 8:54pm OK to empty her cart; emptied, tested, emptied again): on a $270 and a $300 tile set, VALID and all exactly 10%: MAHJMATCH, TLCMAHJ, PPMJ, BOOKANDACHAI, MJTI, LEMAHJ10, SETTHEMAHJ. NOT VALID (dead codes Google still lists): TLCMAHJ10, MJTARA, VVMCTILES20, YOBOTORAYITO, SIMPLYCODES122 (fake test code refused too). Google's opening sentence for Peace Love names 6 codes and 2 of them (TLCMAHJ10, MJTARA) don't work. Nobody has a bigger Peace Love code than us.
- READ: for both brands the money is lost to ORDER in the AI Overview, not to better deals. A rate ask would not change Google's order; an exclusive higher code (e.g. 15%) might, since Google likes to lead with the biggest number.
- 11:05pm tiffanybrie@ SWEEP (Tiffany asked: did we get every order email?). Search after Nov 1 for referral/order/commission mail. Every order email there is already in HQ money (Amanda Toppe Nov 2/5/7/10; Hip Hip 36093396 Nov 21; Mahj Squad; Bam Bird / Mini Mahjer / Bam! / Splash stacked threads, all filled from her dashboard screenshots). So the drops for Amanda Toppe, Hip Hip and Bam! Let's are REAL, not missed emails. Royal and Middle & Main report to the UpPromote Marketplace (mahjmatchmaker@), so their drops are real too.
- FOUND: Amanda Toppe emailed affiliates Nov 18 (tiffanybrie@, unread by us): Black Friday BLACKFRIDAY20 sitewide, affiliate CODES DO NOT STACK, earn only through the personal AFFILIATE LINK from the Peaches dashboard (Links & Promo Codes). Our code page links use ?ref=mahjmatchmaker; not confirmed that this is the Peaches affiliate-link format. Next (Chrome): open Peaches dashboard > Links & Promo Codes, copy the real affiliate link, compare; fix the route if different. Payouts every other month (next January).
- GAP: brand-to-affiliate emails that land in tiffanybrie@ (not order notices) were never read by any task. Fix queued: the sales check's tiffanybrie@ pass must also list non-order affiliate emails from partner brands (BCC 'Hi Affiliates' letters) to Main the same day.
- 11:10pm OMM RATE WATCH (Tiffany Dec 2 11:01pm: when does OMM's 20% end?): CORRECTION 11:15pm: the date on record IS Nov 25 (ANSWERS Oct 27 + Oct 29, content plan, release calendar, rules audit M11 "OMM 20% ends Nov 25"); Main wrongly said "no date on record" at 11:01pm. Source email not found in tiffanybrie@ (likely the Mentor FB group). The weekly SEO task prompt says "through Dec 2026" (conflict). Nov 5 she said it will drop to 10%, date not given; no OMM rate email in mahjmatchmaker@. Marketplace still pays 20% on every OMM order through Dec 2 ($81 -> $16.20). RULE for every money read: compute OMM commission / sale per row; the first row at 10% = the drop date: note it in money/<date>, REVENUE-WATCH and HQ brain the same run.

- Dec 2 11:15pm AMANDA TOPPE LINK: her "portal" is GoAffPro (amandatoppeliving.goaffpro.com), not Peaches. GoAffPro stores page gives Referral Link https://www.amandatoppeliving.com/?ref=mahjmatchmaker + code MAHJMATCH = exactly what we use; amandatoppeart.com loads the GoAffPro tracker. No link change needed. Her 0 since Nov 10 is real (BF sitewide 20%, codes do not stack).
- Dec 2 11:05pm TIFFANY FOUND IT (Mahji Mentor group post): OMM 20% runs THROUGH THE END OF THE YEAR (Dec 31, 2026). Nov 25 in the notes was WRONG. OMM back to 10% from Jan 1, 2027. Rate watch stays (first 10% row = drop date).

- Jan 1 2027 OMM RATE WATCH CLOSED: first 10% row is Jan 1 (#325843, $10.80 sale, $1.08, 10:11am ET). #325811 (12:38am ET) still paid 20%. Compare OMM dollars to December with this in mind; compare order counts.

## STATUS LADDER (Tiffany Dec 3 2026 2:47pm)
Not "never sells" for 0 orders in 30 days. Every partner brand gets one status from brand_watch.py: never ever sold (since the first money doc) / not sold in 7+, 14+, 30+ days / holding / growing / DECLINING (this week under 80% of the average of the 4 weeks before). Weekly order average should hold or rise; a falling one is (a) noticed in the daily brain and (b) investigated the same day with a written cause (code, Google, brand sale, tracking, season). Mini Mahjer moved to ShopMy Dec 3: its UpPromote rows are no longer a sales signal; read ShopMy.

## DAY BASELINE = TRAILING DAILY AVERAGE, NOT THE SAME WEEKDAY (Tiffany Dec 5 2026 8:18-8:20am)
Same-weekday comparison is worthless ("you're just comparing days"). Any normal week: compare each day with our recent daily average (last 14 days; Q4 holiday spending and showing up more in Google lift it, so keep logging days to learn the true baseline). Her dollar figures were EXAMPLES, not thresholds. What matters: (1) money, but mostly whether our CODE IS STILL POPULATING for a lot of brands; (2) a revenue drop vs the recent average is a red flag; (3) a drop in the NUMBER OF BRANDS SELLING is a red flag too, even when dollars look fine (one big order can hide it); (4) orders count beside dollars. Cyber Week (through Dec 6) still carries deals: say so beside the number. brand_watch.py dayflags() uses the trailing 14-day average for orders, dollars and brands selling.
