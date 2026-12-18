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
