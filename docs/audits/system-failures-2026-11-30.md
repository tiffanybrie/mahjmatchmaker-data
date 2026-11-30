# System failures, Nov 30 2026

## Nov 30 ~6pm: four new Let's Be Besties mats refused as "renamed listings" (FYM 1.24.5 build, Find Your Mat-ch thread)
- What: the adds run for 1.24.5 refused Mahj in Motion and three other new LBB mats as renames of letsbebesties.com/lillian-claire-designs-artist-mahjong-mat. They are new designs; the only overlap is the artist words in the handle.
- Why it got through: the rename check (added this afternoon) treated "could not read the old product page" as "the old page is gone". This cloud shell cannot reach any shop host, so every read fails and every word-overlap looked like a rename.
- Mechanical fix: adds1245.py and the template adds1242.py now refuse only on a real HTTP 404 and print "could not read ... not treated as renamed" otherwise. Caught before ship by checking the SKIP lines against the browser read.

## Nov 30 ~7pm: the Shopify Collective (resale) check passed every item without reading it
- What: the resale check in the adds scripts returns "not a resale" when it can't read the listing, so in a cloud session (no shop access) it never ran. No resale got in this time because the 1.24.5 items came from the browser store read, which drops Collective listings.
- Why: the check failed open (an unreadable listing counted as clean).
- Mechanical fix: adds1245.py + template adds1242.py now refuse an unreadable listing unless the spec sets resale_checked_in_browser with what was read (config/fym-adds-nov30-v1245.json does).

## Nov 30: the FYM gate cannot run in a fresh session
- What: builder/fym_gate.py needs work/albums.json (gitignored, never committed) and a build dir holding every photo folder, mc chunk and hd file across ~40 pinned release folders. A fresh cloud session has neither, so 1.24.5 needed an hour of reassembly before the gate could run.
- Fix: builder/fym_fix_nov30c/gate_dir.sh assembles the merged build dir from a sparse fym-site-preview clone; the album-name stand-in is scripts/social/its_a_match/albums-live-oct21.json (same input for baseline and new build, so the comparison is fair).
