# Where the indexing record lives in HQ (the task and Main both follow this; it wins over INDEXING-RUN.md step 3)
HQ artifact slug 5f9eff6f-cb0b-483a-a292-78d3967a86ef (load the claude-artifacts db tools with ToolSearch). Doc: `hq/indexing-ledger`.
Fields: `rows` (array of strings, oldest first: "YYYY-MM-DD HH:MM | /page | who | OK or REFUSED | note"; a time ending in ~ is approximate), `limit` (11), `lastSitting` {date, result, waiting[], next}, `updatedAt`, `updatedBy`, `about`.

HQ IS THE RECORD (Tiffany Dec 7: "you don't just update it for me, you update it for you").
1. START of a sitting: db_get hq/indexing-ledger. Its last row must match the last line of docs/google/INDEXING-LEDGER.md. If they differ, STOP and work out which is missing a line before any request (add the missing line to the one that lacks it; if you cannot tell, treat it as step 5 of INDEXING-RUN.md, "unexplained").
2. After EVERY request (same step as the click, with the repo ledger line): db_get the doc, then db_write op "merge" with ifVersion = the version just read and data {rows: <all existing rows + the new row>, updatedAt, updatedBy: "indexing task"}. A merge replaces the whole array, so send every existing row unchanged plus the new one. If the write is refused for a version conflict, read again and resend.
3. END of a sitting: merge `lastSitting` {date, result: "<N accepted, M refused>", waiting: [pages still waiting, with the reason], next: "<next sitting day and time ET>"}.
4. The slot count is still computed by scripts/checks/indexing_slots.py from the repo ledger; rule 1 keeps the two identical.
Also still prepend the day's one-line summary to hq/indexing `quota` (the text her Google tab shows today) until the Google tab is redrawn from hq/indexing-ledger.
