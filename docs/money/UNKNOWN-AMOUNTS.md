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

## Mini Mahjer: UpPromote tracks, ShopMy pays (Dec 14 2026)
Tiffany's screenshots of Mini Mahjer's own UpPromote commission list (af.uppromote.com/1a09ad-37, her sign-in) show every Mini Mahjer order ShopMy shows, same order totals and the same 15% commission, plus 2 orders ShopMy never listed or we missed: Dec 7 #27145 1:23pm $5.94, Dec 12 #27633 11:08pm $5.94 (both now on the Money tab). Reading: the MAHJMATCH code still lives in Mini Mahjer's UpPromote; ShopMy's 'Mini Mahjer Code MahjMatch' rows are fed from it and ShopMy does the paying (Mini Mahjer said payouts are automatic through ShopMy now). UpPromote is the complete order list; ShopMy can miss one. Watch: whether ShopMy ever pays #27145 (Dec 7) - if not, that's $5.94 to ask Mini Mahjer about. Mini Mahjer is NOT on the UpPromote Marketplace; we never sign into its own dashboard; her screenshot is the only full read.

## Dec 15 2026 12:40am: "7 + 1" bug (Tiffany: should be 5 + 3)
The Dec 14 close-out wrote `missing: ["Bam Bird Boutique (3 orders)"]` as text. The HQ page counted any text entry as 1 unknown order, so Bam Bird showed 7 known + 1 "?" when it was 5 known + 3 "?". Fixed on the page (version 1797312805-7ba9): `mObj()` reads the "(N orders)" number from a text entry. Writers should still use `{brand, count}`. Her 9 lines on UpPromote = 8 orders + 1 refund row (#38343). All 8 amounts are now filled in from her 12:29am screenshot: +$81.00, Bam Bird $181.35, day total $952.93.
