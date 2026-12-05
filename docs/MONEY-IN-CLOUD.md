# Money lives with Duet, in the cloud (Tiffany Dec 5 2026 8:45-8:56am)
Her words: "It's dumb to have money depending on the laptop when it could be done in the cloud. So money should live with Duet."
Why: the laptop sales check reads nothing when her laptop is closed. Fri Dec 4: the 8:04pm, 10:04pm and 12:04am runs never happened; the close-out fired at 8:18am.
She signed Duet's cloud browser in to the UpPromote Marketplace and GoAffPro on Dec 5 8:56am.

## Who does what
| Piece | Owner | Where |
|---|---|---|
| UpPromote Marketplace commissions (amounts) | Duet | cloud browser |
| GoAffPro Dashboard "Recent Orders" (amounts) | Duet | cloud browser |
| mahjmatchmaker@ order emails (counts for brands not on the two dashboards) | Duet | Gmail connector |
| tiffanybrie@ inbox brands (Bam Bird, Hip Hip, Mahj Squad, Amahj, Let's Mahj-On, Amanda Toppe...) + ShopMy | laptop sales check (trig_01XtVMqKNdDUQttmDFqpFMcL) and her screenshots | her Chrome |
| Checking Duet's numbers, the daily brain, brand watch, alarms | Main | HQ + repo |
The two dashboards + mahjmatchmaker@ mail were $944 of the $1,106 on Dec 4 (85%).

## Duet's seven reads (ET): 10:04am, 2:04, 4:04, 6:04, 8:04, 10:04pm, 12:04am close-out
Each read, all three cloud places, then write HQ `money/<date>` (pin the version, keep every other field):
- one row per brand: brand, orders, commission, note (order numbers + times + source);
- total, sales (order count), mtd (yesterday's mtd + today's total), lastCheck (ISO);
- checkLog entry {at, by: "Duet cloud <time>", read: "Marketplace N rows + GoAffPro N rows + mahjmatchmaker@ emails"};
- email-only orders: commission null, listed in missing[]; never estimate; refund rows are noted, not counted.
Close-out (12:04am): re-read both dashboards for the day just ended AND the day before; add late orders; `partial=false` only when missing[] is empty.
Signed out in the cloud browser: ONE item at the top of hq/now `vip` + one push to her the same hour. Never type a password.

## Reading the tiffanybrie@ order mail (Dec 5 lesson)
Order notices there are FILTERED out of the inbox into the label Affiliate/Orders. Search the label (`label:affiliate-orders after:<date>`), never `in:inbox`: an inbox-only search shows nothing (Main's Dec 4 2:50pm "no new order emails" was wrong for this reason: Bam Bird had orders).

## How Main checks it (mechanical)
- `python3 scripts/checks/money_check_gate.py <exported money doc> [--closeout]` must print PASS before anyone says "money checked" or "closed": newest checkLog entry names the places read, lastCheck is under 150 minutes old during the day, and (close-out) no order without an amount.
- First Main turn each morning: yesterday's doc through the gate with --closeout. FAIL = fix it in that turn (Main reads the dashboards in her Chrome if up) and a line in docs/audits/system-failures-<date>.md.
- Amounts she sends as screenshots are written into HQ money in the SAME turn they arrive.

## Changeover
- Until Duet's first full day (7 reads + close-out) passes the gate, the laptop sales check keeps running unchanged as the backstop. Both add only missing orders by order number, so they don't double count.
- After that day: the laptop task's job is only the tiffanybrie@ inbox brands and ShopMy (its prompt change needs her one-tap approve on the Mac; ask once).
