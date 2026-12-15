# Task prompt change for her re-approve on the Mac: sales check (every 2h) + 12:04am close-out

Her ask: Dec 13 7:05pm ("Changing the scheduled task's instructions needs Tiffany's yes. This paste is her ask to fix it."). Main makes the edit on her desktop; she re-approves on the Mac. The rebuild session does not edit task prompts.

ADD to both prompts, in the "read" step:

1. PEACH'S (Amanda Toppe Living). Search mahjmatchmaker@ for `from:support@peachs.co newer_than:2d`. Each order email states Order Total / Promotion / Commission: write that Commission on the Amanda Toppe row for the order's day. Never leave it "?". Once a day (close-out only), read the Peach's dashboard unpaid total (peachs.co/console/#!/programs/1854/affiliate-dashboard, signed in in her Chrome) into the Payout Tracker brands.csv Amanda Toppe note.
2. GOAFFPRO EMAIL FALLBACK (mandatory). If the GoAffPro dashboard fails, retry once. If it fails again, log "GoAffPro dashboard not read this run" (never "Application error" / "site is down" without the retry). Then read every GoAffPro order email in mahjmatchmaker@ for the day (order number, sale, commission) and write each amount. The emails are the full record.
3. ORDER-EMAIL FILE. Write every order email that states a commission to docs/money/order-emails/<date>.json as [{brand, commission, order, sender, read_at}], then run `python3 scripts/checks/money_check_gate.py <doc> --emails docs/money/order-emails/<date>.json`. Say "checked" only on PASS.
4. NETWORK. A brand's network is the sender of its latest order email (docs/money/BRAND-NETWORKS.md). If a sender differs from the table, update the table.
