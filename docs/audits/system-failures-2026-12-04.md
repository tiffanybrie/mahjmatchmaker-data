
## Beaumont carousel unbuilt 19h after her approval (Tiffany Dec 4 8:51am: "How was that missed?")
- MISS: profile text + caption approved Dec 3 1:56-1:57pm; carousel, story, Pinterest pins and HQ Social card not built by Dec 4 8:49am (~19h). HQ said "Fri Dec 4" as its due date.
- WHY THE SYSTEM LET IT THROUGH: (1) the approval was queued as an OVERDUE line, one of ~40 on the front door, with no clock; (2) the afternoon went to the restructure and the evening to money/Google/albums, and nothing flagged that an approved piece of content was aging; (3) I gave the work a date of the next day, which breaks "a deadline is the latest, never the day to start".
- MECHANICAL FIX: scripts/checks/profile_carousel_check.py (new): any config/profiles/<key>.json with approved_by_tiffany and under 7 built slides after 12h FAILS, and front_door.py shows it on every message. Today it fails for Beaumont until the carousel is built.

## Sweet Jojo approval sat ~1 hour unseen (Dec 4)
- Item: Sweet Jojo "account approved" + "coupon MAHJMATCH assigned" emails reached mahjmatchmaker@ 11:41am ET; Tiffany spotted them at 12:39pm.
- Why the system let it through: not a failed check, a gap. Nothing reads mahjmatchmaker@ for approval emails between the scheduled partner watch runs (about 9:23am and 1:23pm); the sales check reads the dashboards and tiffanybrie@, not approval mail; Main's own Gmail reads that morning were narrow (OMM order emails). Approval mail also stays in the inbox (label Programs), so nothing sorted it into view.
- Mechanical fix (to do): (1) every Main turn starts with one Gmail search of mahjmatchmaker@ for `from:(secomapp.com OR goaffpro.com) subject:(approved OR "coupon code")` newer_than:1d, compared against config/partners-pipeline.json; (2) same search added to the 7x/day sales check; (3) front_door shows any pipeline brand with approved=false whose name appears in an approval email. Status: (1) in effect from now; (2) and (3) open on OVERDUE.

## Dec 4 2:50pm - money catch-up read 1 of the 3 places
- Miss: Main's 2:35pm "catch-up" read only the UpPromote Marketplace. GoAffPro (2 Yellow Mountain orders, $27.00) and the tiffanybrie@ inbox were skipped; Tiffany asked why.
- Why it got through: the three-place rule lived only in CLAUDE.md prose; nothing made a run list all three before it could say "money checked".
- Mechanical fix (OVERDUE): money checkLog must carry three timestamps (marketplace, goaffpro, tiffanybrie) and front_door.py treats lastCheck as stale unless all three are within 90 min.
- Also: Tiffany's own signed-in Bam Bird UpPromote tab (af.upromote.com/f3b67f) shows #38886 $153.00 / $15.30 (2:34pm) and #38881 $18.00 / $1.80 (12:45pm) today; neither is in the Marketplace.
