# Unknown order amounts (Tiffany, Dec 12 12:37am)

When an order exists but its commission amount can't be read:

- Write the brand row as `orders: N`, `unknownOrders: <count with no amount>`, `commission: null` (or the known part only, e.g. 45.63). **Never write 0 for an unknown.**
- Also list it in `missing[]` as `{brand, count}`.
- The HQ Money tab then shows `?` in COMMISSION (or `$45.63 + ?`), `?` in PER ORDER, and the day total as `$847.79+ (1 order unknown)`.
- The `?` lives on the Money tab only. Do NOT write to hq/now and do NOT ask Tiffany for screenshots.
- `scripts/checks/money_check_gate.py <doc.json>` FAILS if commission is 0 with unknown orders, or if the rendered Money tab (site/hq/hq-live.html) shows any unknown brand without a `?`. A run may say "money checked" only on PASS.
- When the HQ page changes, refresh `site/hq/hq-live.html` from the live artifact so the gate renders the real code.

## Refunds (Tiffany Mon Dec 14 5:26pm, standing)
"You're going to subtract it from the payout tracker, I would hope." Every refund row (negative commission on a dashboard) is SUBTRACTED on the Payout Tracker: docs/payouts/months.csv 'earned' for the current month = HQ Money tab month-to-date MINUS every refund row posted that month, each listed in 'source' (brand, order, amount, date). Re-upload months.csv to the tracker (datasets/months) the same day. The HQ Money tab day docs keep listing refunds as notes (sales stay gross there); the tracker is where they come off. Dec 1-14: 14 refund rows, -$357.62.
