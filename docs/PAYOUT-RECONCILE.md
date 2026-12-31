# PAYOUT RECONCILE: every tracked dollar is paid, pending, or chased (Tiffany Nov 4 2026, STANDING; Main owns money)

## One record (Tiffany Dec 13 7:03pm: "two copies, one stale". STANDING, read first)
- The ONLY payout record is docs/payouts/*.csv: brands.csv (who owes what), payments.csv (each payout landed),
  moves.csv (money moved/spent out of PayPal, by month), paypal-reads.csv (every payout RECEIVED that a PayPal
  read saw: the gate checks each is in payments.csv), paypal-ledger-<date>.csv (each PayPal read's line-level
  OUTFLOWS: purchases, transfers, fees; moves.csv is built from it). Published to the Payout Tracker https://claude.ai/artifact/Q3r6wMhYLqoyJSYnfKmtH2
  (slug baa7efe7-9730-4fbe-a016-e5943a8ba34d) as datasets/brands, datasets/payments, datasets/moves.
- HQ keeps NO payout numbers. HQ Money tab card "Payouts: who owes what" links the tracker and shows the times in
  hq/payoutTracker (times + url only). The old HQ `payouts` collection (asOf Nov 4) + payouts/paypal-2026-12-13
  are in HQ archive/payouts-2026-11-04/docs/* and git docs/payouts/archive/hq-payouts-2026-11-04.json. Never write
  a doc to any HQ `payouts` collection again: the gate fails it.
- Gate: `python3 scripts/checks/payout_single_source.py` (front door + before any money write). FAIL = an HQ
  `payouts` doc, tracker brands/payments updated.at older than 192h, a PayPal receipt in paypal-reads.csv missing
  from payments.csv, a CSV changed in git after the tracker last published it, or a probe older than 192h.

### WRITE RECIPE (weekly payout pass AND any "update the payout tracker" ask). Exactly these steps:
1. `git pull`; edit docs/payouts/<file>.csv only (a PayPal read: append each receipt to paypal-reads.csv
   (read_at, kind=received) and to payments.csv; outflows go in paypal-ledger-<date>.csv, then moves.csv).
2. Commit + push the CSVs.
3. Copy each changed CSV under /home/user/outbox/ (uploads only work from there), then
   upload_asset(slug baa7efe7-9730-4fbe-a016-e5943a8ba34d, files [{name:<file>.csv, path:...}]) -> new /_blob/ url.
4. db_get datasets/<id> (for its version), then db_write update datasets/<id> with ifVersion:
   source.url = new url, source.name = <file>.csv, updated = {at: <now Z>, by: "Claude"}, edit = {at: <now Z>, via: "claude"}.
5. db_write merge HQ hq/payoutTracker: <id>UpdatedAt = the same time (brandsUpdatedAt / paymentsUpdatedAt / movesUpdatedAt).
6. db_list HQ `payouts` (as_file) + tracker `datasets` (as_file), then
   `python3 scripts/checks/payout_single_source.py --record <hq file> <datasets file>`: must print PASS.
   Commit docs/status/payout-source.json. Delete the outbox copies.
- Amanda Toppe has TWO programs (Dec 13): Peach's (current; support@peachs.co emails carry the commission;
  dashboard https://peachs.co/console/#!/programs/1854/affiliate-dashboard shows unpaid/paid totals only) and
  GoAffPro (store 7167869; Oct-Nov balance in "Pending payments"). Every weekly pass reads BOTH; owed = sum.
  PayPal payer "Amanda Toppe Art".

Her words (Nov 4 2:24pm): "every dollar that we've tracked in the money tab is either just not been paid out yet, or this is
how much of it has been paid out, this is where it went... nobody just doesn't pay... when should we expect to get paid?"

## DECEMBER MONEY STAYS WHOLE (Tiffany Dec 31 2026 11:33-11:35am, standing)
Her words: "I don't want to move out any December money ... I'd rather you be conservative. I just want to make sure I'm not spending December's money yet ... until you tell me, okay, now you're using December's money, and keep my balance for how much of December's money I've cut into."
- Every payout pass and every PayPal read works out: DECEMBER LANDED (every PayPal payment dated Dec 1 on, minus its sep/oct/nov parts; anything not split to a month counts as December) and the PAYPAL BALANCE (pending card charges counted as gone). BUFFER = balance - December landed.
- BUFFER > 0: say "safe to move: $<buffer>" and "December money used: $0". Never round the buffer up.
- BUFFER <= 0: tell her THE SAME DAY, first line, "you are now using December's money", and keep a running line "December money used so far: $<-buffer>" on the Payout Tracker and in each money report until it is back to 0.
- Same rule rolls forward each month (January money once January payouts start landing).
- Dec 31 11:35am: balance about $1,497 (worked from the Dec 28 read $3,824.10 + $1,179.81 in - $3,175.00 transfer - $304.82 new spending - $26.88 pending; NOT read from PayPal), December landed $1,140.21, buffer about $357, December money used $0.

## Rules she set
- Payouts are CASH, almost always PayPal (a handful may be Venmo). The ONLY store-credit brand is Maison Mahj.
  Any other payout as store credit / gift card = flag (Nov 3: Peace Love Mahjong $402.88 as GoAffPro Store Gift Card;
  she is fixing the GoAffPro setting herself).
- Payment emails (PayPal "You've got money", network "commissions sent/paid" emails) land in mahjmatchmaker@ or
  tiffanybrie@: both inboxes are scraped.
- Moving tiffanybrie@ UpPromote accounts to mahjmatchmaker@: one brand at a time (Mahj Squad asked, no reply; Bird & Bamboo
  next maybe). Screenshot the dashboard + earnings history BEFORE any switch request. End state: two dashboards
  (UpPromote Marketplace + GoAffPro).

## The ledger (RETIRED Dec 13 as an HQ collection: the fields below now live in docs/payouts/brands.csv; see "One record")
Per brand: network · account email · payout method (PayPal/Venmo/store credit) · payout schedule + minimum (from the
program terms) · earned by month (from money docs) · paid (date, amount, method, where it landed: PayPal txn) ·
approved-unpaid · pending (in hold/refund window) · next expected payout date · status: OK / DUE / OVERDUE / WRONG METHOD.
Month view: "October earned $X · paid $Y · approved, not yet due $Z · overdue $W".

## Sources
- GoAffPro https://goaffpro.com/affiliate/payouts (+ per-store pending)
- UpPromote Marketplace https://marketplace.uppromote.com (payments tab) — mahjmatchmaker@ brands
- tiffanybrie@ UpPromote brand dashboards (each brand's own af.uppromote.com page; Payments tab), one at a time (sign-out
  problem: docs memory "UpPromote sign-in")
- PayPal activity (read only, never send/transfer): match each incoming affiliate payment to a brand + period
- Gmail both inboxes: "commissions ... have been sent", "You've got new earnings", PayPal receipts
- Program terms per brand (payout cadence, minimum, hold days) → config/payout-terms.json

## Cadence
Weekly (Mondays, with the sales close-out) + the 1st and 16th of each month. OVERDUE (past the program's stated date
+ 7 days, or no payout ever with approved > minimum) → HQ red needs card "Brand owes $X since <date>: ask them?"
(reaching out is HER call; Claude drafts the note).

## Payout Tracker (Tiffany Nov 6 4:20pm: "build the sheet")
Live page: https://claude.ai/artifact/Q3r6wMhYLqoyJSYnfKmtH2 (Dashboard type). Data = two attached CSVs (source of truth copies in docs/payouts/brands.csv + payments.csv).
WEEKLY (Main, standing): read PayPal + GoAffPro + UpPromote payment emails/dashboards, update both CSVs, upload_asset the new file, update datasets/<id> url+name+updated+edit. Every new payout lands in payments.csv the day its email arrives.

## Close October (Nov 7)
Payout Tracker top section 'Close October': payments.csv has account + for_month + sep/oct/nov split + how_sure; moves.csv logs PayPal->Byline transfers she tells us about (Claude never moves money). Safe to move = PayPal October money - moved. Update both files and re-upload when a payout lands or she moves money.

## Unknown payer (Tiffany Dec 9 10:34am: "you would have figured it out by simply typing her name there")
Before ANY ask to her: search tiffanybrie@ in Chrome (mail.google.com/mail/u/1) for the payer's exact name (PayPal receipts carry the note) and mahjmatchmaker@ (connector); "Shopify Inc." = Shopify Collabs payout: list the Collabs brands from "Shopify Collabs" mail in both inboxes and match by date/amount. Ask her only if both searches fail, saying what was searched. Known payer names: Q Third LLC = OMM/Mahjong Co.; Rising Rock = My Fair; Design Mill = Britt Mills; M&L Affairs = Let's Be Besties; Dunedain Group = YMI; Pacific Edge Innovations = Virora; Brandy Martinez = Mahjong Register; Kathrine Zell = Let's Mahj On; Shopify Inc. (May-Jul 2026) = Tigre de Tartán via Collabs (likely).
