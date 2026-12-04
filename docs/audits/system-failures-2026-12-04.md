
## Beaumont carousel unbuilt 19h after her approval (Tiffany Dec 4 8:51am: "How was that missed?")
- MISS: profile text + caption approved Dec 3 1:56-1:57pm; carousel, story, Pinterest pins and HQ Social card not built by Dec 4 8:49am (~19h). HQ said "Fri Dec 4" as its due date.
- WHY THE SYSTEM LET IT THROUGH: (1) the approval was queued as an OVERDUE line, one of ~40 on the front door, with no clock; (2) the afternoon went to the restructure and the evening to money/Google/albums, and nothing flagged that an approved piece of content was aging; (3) I gave the work a date of the next day, which breaks "a deadline is the latest, never the day to start".
- MECHANICAL FIX: scripts/checks/profile_carousel_check.py (new): any config/profiles/<key>.json with approved_by_tiffany and under 7 built slides after 12h FAILS, and front_door.py shows it on every message. Today it fails for Beaumont until the carousel is built.
