# Partner coverage owner (trig_01NB49EuSkvJUxV6TxT77fwe): prompt change waiting for her Mac approval (Dec 5 2026)
Why: every run Dec 2-4 ended "no release (no build workspace)" and still reported success; Sweet Jojo's 53 products sat held.
Changes to the stored prompt (everything else stays word for word):
1. Setup, add: "Build workspace: `git sparse-checkout add builder site-app` in the data repo, and clone branch fym-site-preview to /home/claude/fsp (depth 1, blob:none, sparse `site-app/live.json` + the newest `site-app/fym-v*` dir + `site-app/fym-v72`). 'No build workspace' is never a reason to skip a release."
2. PACE: "~40 new products per run" applies ONLY to the big-catalog brands (10 each). A NEW partner (first_seen under 7 days, or 0 items in the app) gets its WHOLE store in one release the day its code is on file.
3. Step 5 LOG, add a receipt: write `docs/status/coverage-receipt.json` {date, shipped_version or null, items_added, gaps_open}. If gaps_open > 0 and items_added == 0, the title starts "FAILED TO SHIP:" and one OVERDUE line says exactly which step stopped it.
4. Release recipe pointer: copy the newest builder/fym_fix_dec*/adds*.py + its config/fym-adds-*.json spec (Dec 5: adds1259.py, Sweet Jojo 47 mats).
