# System failures Dec 2 2026
- Brand Watch publish pinned a commit that a later rebase rewrote (live.json -> 45a103fe, never on GitHub; page would fall back to the old block). WHY: site_brand_watch_publish.py stashed only block.html before its pull, so with other unstaged files the pull refused silently; the push then failed. FIX: the script stashes everything and refuses to pin if the pull fails. Re-pinned to bf7054a4 by hand.
- Brand Watch gate [6b] flagged a Bird & Bamboo returns-policy line and Charleston's leftover Black Friday banner as sales (noise). FIX: config/brand-watch-banner-ok.json (brand, match text, expiry date) read by the gate.
- Mahjilune, Lemondrop and Bird Bam Tiles (partners since Nov 25-Dec 1) were not in the partner store watcher, so their new products would not be caught. WHY: onboarding added pages and codes rows but no step adds the store to partner_launch_watch.py STORES; partner_checklist flags it only by snapshot host. FIX: added the three today; the onboarding procedure's store-watch step is the partner_checklist 'store_watched' gap, which front_door already shows.
- Mahjilune, Lemondrop, Bird Bam Tiles: code pages live Dec 1, products NOT in Find Your Mat-ch (Tiffany 10:54am). WHY: the onboarding Google Doc said FYM items go "in the match inbox for Main's next FYM build" (no date, no owner action), and partner_coverage could not read their stores, so the front door showed a soft "store not read" note instead of "N items missing". FIX: Doc changed to SAME DAY by Main, done = partner coverage 0 missing; stores added to the watcher; scripts/checks/new_partner_fym_floor.py now blocks every turn end (may_i_stop) and sits at the top of the front door until each new partner is in FYM.
- Brand Watch said "Match it in Find Your Mat-ch" for Something Blue tiles not in FYM. FIX: gate [9] flags it and its fix is ADD TO FYM (never remove the line, her 10:59am).
- Black Friday cards with "no end date given" stayed up after Cyber Monday. FIX: gate [4b]; section renamed "Black Friday + Cyber Monday deals still on", only live ones.
- partner_coverage name-matched Something Blue TILES to the existing Something Blue MAT, so the tile set never showed as missing. To fix: name match within the same kind only.
- Weekly FB group post: draft sent 1:20am Tue (not Monday), not openable, never followed up. FIX: Monday 10am wake each week delivers the draft as an image in chat + HQ ten; Tuesday post only after her yes.
- FB draft named 2 of Miss Mahjong's 5 new mats. WHY: typed by hand from a quick Brand Watch look, no list of what earlier posts featured. FIX: scripts/social/fbgroup/week_items.py lists every partner launch since the last post + anything never featured; the Monday wake builds from it.

## 12:45pm Brand Watch publish re-pinned the OLD block
- Miss: after FYM 1.25.5 shipped, the publish printed PUBLISHED with the 11:04 commit; the Something Blue FYM line never went out on that run.
- Why: (1) the publish script only pins; the build (scripts/site_brand_watch.py) must run first, and the usage line only said 'edit block.html'. (2) Two stashes were popped in the wrong order, so the pull aborted and the block was left in a stash, yet the script went on.
- Fix: publish script now uses ONE stash and exits non-zero if the pop fails; build ran (8810f5c3 live with the line). Rule: after any curated edit, run site_brand_watch.py (it builds AND publishes).

## 5:20pm Spools "14 mats not in FYM" was mostly noise
- Miss: partner_coverage listed 14 Spools mats missing; 17 of Spools' mat listings are Let's Be Besties products resold through Shopify Collective (vendor LBB, tag Shopify Collective). Only 4 Spools-vendor mats were really missing.
- Why: the partner snapshot never stored vendor/tags, so coverage could not tell a resale from the brand's own product (the same thing let Noli June resales in on Oct 31).
- Fix: partner_launch_watch.py slim() now stores vendor + collective; partner_coverage.py skips collective items and handles in config/collective-resales.json. The 4 real mats shipped in FYM 1.25.6.

## 7:25pm fym-v125-5/index.html kept changing in the working tree
- Why: the combined gate dirs (/tmp/g1255 -> g1256 -> g1257, made with cp -a) held index.html as a SYMLINK to fym-v125-5/index.html; copying each new build's index.html into the gate dir wrote through the link into the 1.25.5 build. Live was never affected (1.25.5 is pinned to a commit; the change was never committed) and each gate did read the new build.
- Fix: builder/make_gate_dir.sh builds the gate dir with a real index.html (rm first, refuses if it is still a link). Use it for every FYM gate run.

## 8:50pm Dated stock lines on code pages; Lucky Daughters re-added
- Miss 1: Britt Mills (and 10 other) code pages carried hand-typed dated / stock-status lines ("arriving mid-November", "coming soon", "(pre-order)"). Why: page templates allowed news lines and nothing checked them. Fix: scripts/checks/evergreen_check.py (FAILs those patterns on every live code page); pages queued for Thu Dec 3; to be wired into the publish step.
- Miss 2: Lucky Daughters put on the HQ apply list though their Oct 7 email said no program (ANSWERS Nov 8; link-routes route 'none'). Why: followed an old OVERDUE line without checking ANSWERS/link-routes. Fix: removed the same turn; rule: before adding any brand to hq/applyList, read link-routes.json + grep ANSWERS for the brand.

- 11:15pm OMM 20% end date: Main told Tiffany "no end date on record" while 6 docs said Nov 25. WHY: grep was for an email, not the notes. FIX: REVENUE-WATCH corrected; rate-watch rule (first 10% row = drop date) stays. Mahji Mentor check sat OFF Nov 25-Dec 2: the "default ON Tue" DESK line had no wake/gate. FIX: OVERDUE line (front door shows it every message).
