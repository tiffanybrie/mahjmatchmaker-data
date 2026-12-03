#!/usr/bin/env python3
"""Payout Tracker freshness gate (Dec 3 2026: the tracker sat 3 weeks behind PayPal; 13 payouts missing).
FAIL when docs/payouts/payments.csv has no row in the last 8 days, or brands.csv was not re-read in 8 days.
Sources that need NO PayPal sign-in (use all three):
  1. tiffanybrie@ Gmail (mail.google.com/mail/u/1): from:service@paypal.com "sent you" / "has sent you", Wise, Zelle
  2. UpPromote Marketplace commissions list, Last 90 days, by Status (Paid / Approved / Pending) per brand per month
  3. GoAffPro goaffpro.com/affiliate/payouts (Pending payments + Payment history)
Then: update docs/payouts/*.csv, upload_asset to artifact baa7efe7-9730-4fbe-a016-e5943a8ba34d, update datasets/brands + datasets/payments.
"""
import csv, sys, re, datetime, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
today = datetime.date.today()
MAX = 8
fails = []
pay = list(csv.DictReader(open(root / "docs/payouts/payments.csv")))
dates = sorted(r["date"] for r in pay if re.match(r"\d{4}-\d\d-\d\d", r.get("date", "")))
last = datetime.date.fromisoformat(dates[-1]) if dates else None
if not last or (today - last).days > MAX:
    fails.append(f"no payout logged since {last} ({(today-last).days if last else '?'} days): read the three sources")
br = list(csv.DictReader(open(root / "docs/payouts/brands.csv")))
reads = []
for r in br:
    m = re.search(r"Read (Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov) (\d{1,2})", r.get("note", ""))
    if m:
        mon = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split().index(m.group(1)) + 1
        y = today.year if mon <= today.month else today.year - 1
        reads.append(datetime.date(y, mon, int(m.group(2))))
newest = max(reads) if reads else None
if not newest or (today - newest).days > MAX:
    fails.append(f"brand balances last read {newest}: re-read Marketplace statuses + GoAffPro pending")
over = [(r["brand"], r["past_due"] or r["still_owed"]) for r in br if r.get("status") in ("Overdue", "Never paid", "Problem")]
late = [(r["brand"], r["still_owed"], r["expected_by"]) for r in br
        if r.get("expected_by") and re.match(r"\d{4}-\d\d-\d\d", r["expected_by"]) and float(r.get("still_owed") or 0) > 0
        and (today - datetime.date.fromisoformat(r["expected_by"])).days > 7 and r.get("status") not in ("Overdue", "Never paid", "Problem", "Action")]
if late:
    fails.append("past expected date by 7+ days and not marked: " + "; ".join(f"{b} ${o} (due {e})" for b, o, e in late))
print(("FAIL " if fails else "PASS ") + "payout_tracker_check: last payout logged " + str(last) + ", balances read " + str(newest))
for f in fails: print("  - " + f)
if over: print("  chase list: " + "; ".join(f"{b} ${a}" for b, a in over))
sys.exit(1 if fails else 0)
