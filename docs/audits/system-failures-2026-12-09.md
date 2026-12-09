
## HQ showed old Google + Money numbers as current (Dec 8 and Dec 9)
- What: the "Google + Money" card on HQ Now was a hand-written text blob (hq/now.brain). When the daily write was missed, the card kept showing the old numbers. Same risk for task, next, fyi, albumFocus.
- Why the system let it through: the page displayed whatever was last typed, with no date test; no check compared the card's date to today.
- Mechanical fix (Dec 9, rebuild session): (1) HQ page computes the card live from money/* and aioCloud/* (incl. batch docs, which the page did not read before); (2) every hand-written block is hidden past its window with a grey "Claude hasn't updated this since <date>"; (3) scripts/checks/hq_fresh_check.py fails when brain/task/next are not dated today or money/<today>.lastCheck is over 3h old (9am-midnight ET), wired at the top of scripts/hooks/front_door.py. Limit: Python cannot read the HQ database, so the check reads docs/status/hq-snapshot.json, which sweeps/chats rewrite after reading HQ; a snapshot over 3h old fails as "HQ NOT READ".
- First result: FAIL hq/now.next has no dates (Main's items are undated); Main must write nextAt or per-item at.
