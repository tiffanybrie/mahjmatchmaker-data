# Money report: orders always counted, dollars only when known (Tiffany Dec 7)

Where she looks: the HQ MONEY GRAPH/report, several times a day. A "?" there is her signal that she must send screenshots. A task-list entry alone is not enough; she may never open the task list.

## Two eras (Tiffany Dec 7): group dashboards are the RULE, screenshots the exception
- mahjmatchmaker@ brands: orders AND dollars come from the group dashboards. UpPromote Marketplace is very accurate: read it, do NOT also search email, log each email as an order, and re-verify against the dashboard (that was the pre-dashboard era). GoAffPro Marketplace may LAG: it must be tested (below) before anyone trusts it fully.
- tiffanybrie@ brands (individual UpPromote screens, never signed in by Claude): the ONLY way to see sales is the email. Count every order from the email (order number logged). Dollars are unknown until she sends a screenshot.

## Rules for the tiffanybrie@ brands (email-counted, screenshot-priced)
1. Every order is counted from the email the moment it arrives; the count never waits for a screenshot.
2. Dollars come only from her screenshots. Per brand per day show two parts: Orders `known + unknown` (e.g. `3 + 2`) and Money `$111 + ?`. The "?" stays while any order that day has no amount.
3. When more orders arrive after a screenshot was processed, the unknown part grows (`3 + 3`) and the money keeps its "?". Never bump the count and leave the old dollar figure looking final.
4. The "?" on the HQ money graph is her signal of which brands need screenshots (brand + order numbers). Day totals and month-to-date carry the "?" too.
5. ONE HQ entry "Screenshots needed"; whoever logs the screenshots fills the amounts, removes the "?", and closes the entry. The graph is the source of truth; she may never open the task list.
6. Never open or sign in to individual UpPromote brand screens.

## GoAffPro lag test (to figure out, because she must not learn tomorrow she was shorted)
- For 7 days log, for every GoAffPro order email on mahjmatchmaker@, the time the email arrived and the time the order first appears on the GoAffPro dashboard. Report max/median lag and any order seen in email but not on the dashboard.
- Until the test shows the lag is small, keep a cheap SAFETY NET for GoAffPro only: compare the day's GoAffPro emails to the dashboard and show any gap as "+ N not yet on dashboard". If the lag is real, say so on the report instead of under-reporting. Drop the safety net only on her word.
- UpPromote Marketplace: no email cross-check needed.

## Checks (mechanical, not memory)
- tiffanybrie@ brands: every order number in the day's emails exists as a row; a row with no amount forces "?" on its brand/day and on the totals.
- No brand/day total is final if any row lacks an amount.

## Owner / where built
HQ money graph and the sales-check task prompt are Main's/laptop-task territory (dashboards and task prompts are not edited from the rebuild branch). This file is the spec. Add as an acceptance test for rebuild step 6 (proof-of-run).
