# Brand networks: who sends the order email

Rule (Tiffany, Dec 13 7:05pm): **a brand's network is the sender of its latest order email.** Record it here, with the date of that email. Never take it from old notes. When a new email comes from a different sender, update the row the same run.

| Brand | Network (current) | Latest order email sender | Seen | Older program still owing | PayPal payer name |
|---|---|---|---|---|---|
| Amanda Toppe Living | Peach's (program 1854) | support@peachs.co (to mahjmatchmaker@ since Dec 13; tiffanybrie@ before) | Sat Dec 12 2:21pm, $184.50 order, commission $17.45 | GoAffPro store 7167869: $61.70 pending, never paid (Oct 8 / 29 / 31 orders) | Amanda Toppe Art |

Treat Peach's $48.05 unpaid and GoAffPro $61.70 pending as separate debts until shown otherwise (Payout Tracker brands.csv: owed $109.75).

## Order emails are money (CLAUDE.md 11b)
- An order email that states a commission ("Commission $X": Peach's, GoAffPro) gets that amount written on the day's row that run. "?" is only for emails with no amount (UpPromote-style).
- The sales check writes every such email to `docs/money/order-emails/<date>.json`: `[{brand, commission, order, sender, read_at}]`. `scripts/checks/money_check_gate.py` reads that file (or `--emails FILE`) and FAILs when a brand with an email amount shows "?", $0, or less than the emails say.
- When a dashboard read fails, retry it once. If it fails again, log "<site> not read this run", never "the site is down". Then read that network's order emails, which are the full record for GoAffPro. GoAffPro's Orders page lags about a day; Recent Orders on the dashboard and the emails are current.

## GoAffPro at EVERY run (Tiffany Fri Dec 18 11:42am, standing)
"GoAffPro brands should get added throughout the day at every sales check just like UpPromote." Every sales run (not only the 12:04am close-out) reads GoAffPro: the dashboard if it loads (retry once), and in any case every GoAffPro "New referral order" email in mahjmatchmaker@ for the day (from no-reply@goaffpro.com; display name = brand; order, amount, commission are in the email). Each amount goes on money/<date> in that run. A note saying "GoAffPro not read this run; emails only at close-out" is a FAIL. Dec 18 10:04am run skipped them; Main added Miss Mahjong #27901 $33.75 and #27902 $13.50 at 11:50am.

## Denied commissions = RED FLAG the same run (Tiffany Fri Dec 18 12:35pm, standing)
"They have to be pending or approved. If they're denied, they need to be red flagged ... I shouldn't be the one bringing it to our attention." Every sales run: (1) read the Status column on the Marketplace and GoAffPro for today AND the last 14 days (a pending order can flip to Denied days later); (2) search mahjmatchmaker@ and tiffanybrie@ for subject "denied" newer_than:2d. ANY Denied row or denial email -> the same run writes a top item on HQ hq/now "vip" (brand, order numbers, amounts, total at stake, when denied) and one push; the day's Money doc lists them under "denied" (not counted in the total, like refunds: shown beside it). A denial mentioned only in a run note is a FAIL. First case: Britt Mills denied 5 on Dec 18 9:44am (referrals 37024564, 37030753, 37033382 from Dec 16; 37067161, 37071611 from Dec 18); the 10:04am run saw 2 "Denied" rows and only noted them; Main saw the email at 11:50am and did not flag it.

## Store credit is not cash (Tiffany Sat Dec 19 12:37am)
"Maison Mahj is store credit, fyi. As is Peace Love Mahjong until I meet their threshold." Both are already marked Store credit on the Payout Tracker (brands.csv). Rule for every money report, day summary and projection Main writes: say the cash number and the store-credit number separately (store credit = Maison Mahj + Peace Love Mahjong until she says PLM crossed its threshold); never call a day "$X" in cash terms with store credit inside it. Dec 18: $1,994.23 total = $1,325.33 cash + $668.90 store credit (Maison $654.50, PLM $14.40). December to Dec 18: $17,403.85 total = $16,236.87 cash + $1,166.98 store credit (Maison $928.00, PLM $238.98), before refunds.
