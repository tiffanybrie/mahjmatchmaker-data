# Money report: orders always counted, dollars only when known (Tiffany Dec 7)

Where she looks: the HQ MONEY GRAPH/report, several times a day. A "?" there is her signal that she must send screenshots. A task-list entry alone is not enough; she may never open the task list.

## Rules
1. EVERY order is counted, from the email (order number logged), the minute it arrives. Order COUNT never waits for a screenshot.
2. DOLLARS come from the UpPromote Marketplace (mahjmatchmaker@ brands) or from her screenshots (brands still under tiffanybrie@). Chrome cannot read dollars for the tiffanybrie@ brands. Never use or sign in to individual UpPromote brand screens.
3. A brand/day never shows a dollar total as if complete when any order has no amount. Per brand per day show two parts:
   - Orders: `known + unknown`, e.g. `3 + 2` (3 orders with amounts, 2 orders counted from email with no amount yet).
   - Money: `$111 + ?`, a "?" whenever at least one order has no amount. No "?" only when every order that day has an amount.
4. When more orders arrive after a screenshot was processed, the unknown part grows (`3 + 3`), the money keeps what is known and gains the "?" (`$111 + ?`). NEVER bump the count to 6 and leave the old dollar figure looking final.
5. Any "?" on the graph is the at-a-glance indicator of which brands need screenshots. The graph shows which brand and which order numbers.
6. ONE HQ task entry: "Screenshots needed: <brands and order numbers>". It is created when the first "?" appears and updated in place (not duplicated).
7. CLOSING: when her screenshots arrive, the task that logs them fills in the amounts, removes the "?" for those orders, AND closes the single HQ entry. She may answer straight from the money graph without opening the task list, so the graph is the source of truth and the closer must close the entry herself.
8. Day totals and month-to-date also carry the "?" while any order is unpriced.

## Checks (mechanical, not memory)
- Every order number in the day's emails exists as a row; a row with no amount forces "?" on its brand/day and on the totals.
- No brand/day total is final if any row lacks an amount.

## Owner / where built
HQ money graph and the sales-check task prompt are Main's/laptop-task territory (dashboards and task prompts are not edited from the rebuild branch). This file is the spec. Add as an acceptance test for rebuild step 6 (proof-of-run).
