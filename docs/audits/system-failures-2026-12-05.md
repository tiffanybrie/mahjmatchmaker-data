# System failures Dec 5 2026

## Fri Dec 4 money close-out ran 14h late; screenshots not written to HQ
- Misses: 12:04am close-out fired 8:18am; Main wrote "to do" at 2:50pm and let the chain lapse; Main logged her 8:16am screenshots to the repo but not to HQ money until she asked. Mahj Squad #4303 (Dec 3) never counted.
- Fixed: money/2026-12-04 closed 34 / $1,106.55; money/2026-12-03 45 / $1,067.64.
- Mechanical fix (OVERDUE): front_door alarm when a scheduled money run is >60 min late; screenshots of amounts are written to HQ money in the same turn (no repo-only logging).

## Sweet Jojo not in Find Your Mat-ch (Tiffany 8:34am)
- Miss: 5 tile sets + 48 mats never brought in after Dec 4 onboarding.
- Why: Main never added Sweet Jojo to config/code-truth.json, so partner_coverage held every item as "no working code"; and the brand had two names (link-routes 'Sweet Jojo Designs', page 'Sweet Jojo Mahjong'), which partner_coverage could not join.
- Fix: code-truth terms/pct/aliases/page_brand added; partner_coverage.py now joins brands through code-truth aliases. Sweet Jojo now shows 53 items missing -> the coverage owner (1:47pm daily) brings them in; Main does the Boho Wildflower link swap in the same release.
- Wider: partner_coverage shows 24 of 48 partners with gaps (e.g. Miss Mahjong 4 mats, Tigre 4 mats, OMM 5 mats, My Fair 7 sets, Bespoke 7 sets, Virora 2 sets, Hip Hip 1 set + 1 mat). The daily owner runs at ~40 items/run and its last run (Dec 4) reported success, so the backlog is pace, not a stopped job; review by her decision on spare usage.
- Onboarding gate (OVERDUE): partner_checklist.py must FAIL a new partner that is on the codes page but missing from code-truth terms.

## Zero-sale brands never shown (Tiffany 8:36am)
- Miss: agreed earlier that partners with no sales show as $0; HQ "How the brands are shifting" only listed brands that sold (and dropped small movers).
- Fix (HQ v1796477807-2124): every live/approved partner with no sale in either period is listed at the bottom as "$0 → $0 · no sales in either period" (red); small movers no longer dropped. New "Brands selling by day" chart under Commission by day (same range buttons, 7-day line, red bar = under 60% of the 14 days before).
- Gate added: partner_checklist.py now fails a live partner with no confirmed code in config/code-truth.json (front door shows it). First run found two more: I Love Mahj, Fait à Main.

## Review of this morning's fixes (Fable, 8:45-9:00am)
- HQ $0 list matched brand names exactly: Amahj, Britt Mills, Middle & Main, Let's Mahj On would have shown as false $0. Fixed (name normaliser), HQ v1796478541-2fac. Sweet Jojo HQ row was stale ("page not built"): updated.
- partner_checklist --front only printed non-live partners, so the new code-on-file gap never reached the front door. Fixed: prints "NEW PARTNER CODE NOT ON FILE" for live partners (I Love Mahj, Fait à Main today).
- Money gate was only a note. Built scripts/checks/money_check_gate.py (3 places named in newest checkLog entry; lastCheck age; --closeout needs no '?' rows). Tested on a 1-of-3 read (FAIL) and the closed Dec 4 doc (PASS).
- Money to the cloud: HQ handoff 2026-12-05-money-in-cloud to Duet (her 8:45am ask).
- Unsupported claim corrected to her: "coverage task shipped nothing since Nov 11" is verified only for Dec 2-4 (shallow git history).

## tiffanybrie@ order mail read from the inbox only (found 9:50am)
- Miss: Main's Dec 4 2:50pm "no new order emails in tiffanybrie@" searched in:inbox; the order notices are filtered to label Affiliate/Orders, so Bam Bird/Hip Hip/Mahj Squad orders were invisible to that search.
- Fix: docs/MONEY-IN-CLOUD.md now gives the label search; money/2026-12-05 started with the label read (Bam Bird 2 orders).

## Store watcher hid 39 of Sweet Jojo's 97 products (found 10am while building the tile sets)
- Miss: config/partner-products-snapshot.json held 9 tile sets for Sweet Jojo; the store has 30 (+7 rack sets, +3 mats). partner_coverage therefore said "5 tile sets missing" when 30 were.
- Why: scripts/watch/partner_launch_watch.py kind_of() dropped any title with "bag" unless it said "tiles"/"mat" ("... Tile Set (160pc) ... with Travel Bag", "Racks with Pushers & Travel Bag"), SKIP dropped "hat" (Green Hat, Green Bird Hat) and "class" (Purple/Green Classic); partner_coverage BAD dropped "travel"/"bag" again.
- Fix: kind_of keeps any title that names a tile set / mat / racks; "with Travel Bag" is not travel-size; SKIP 'hat/cap' only when the title is not a set/mat; `\bclass(es)?\b`; partner_coverage strips the packaging phrase before BAD. Re-read: 52 mats, 30 tile sets (+Single Tiles), 7 racks.
- Still to do (OVERDUE): re-run the watcher for ALL stores with the fixed classifier and review what newly appears (other brands' "Classic" / "with bag" sets were hidden the same way).

## Sales check leaves its Chrome tab groups open (Tiffany 10:58am, screenshot: 6 "Sales check: two..." groups)
- MISS: each laptop sales-check run opens its own tab group (Marketplace, GoAffPro, Gmail) and ends without closing it. CLOSE YOUR TABS rule (Oct 22) broken by a scheduled task, not a chat.
- WHY THE SYSTEM LET IT THROUGH: the rule lives in CLAUDE.md; the task's own prompt has no "last tool call = close every tab in your group" step, and nothing checks for leftover groups. Another session cannot close them: tabs_context only shows a session's own group (Main sees only the Awin tab).
- MECHANICAL FIX: (1) money moves to Duet's cloud browser (docs/MONEY-IN-CLOUD.md), so the laptop sales check stops opening tabs once it is trimmed to the tiffanybrie@ inbox read; (2) the trimmed prompt ends with the close-tabs step and "close leftover groups named 'Sales check' first" (prompt change = her Mac approval, same approval as the trim); (3) until then Main closes leftover groups by hand when she says yes (computer use), or she closes each group with right-click > Close group.

## Brand Watch auto-add wrote 6 false "New on their site" rows (caught by Main 12:15pm before any publish)
- MISS: after the store-watcher classifier fix, old listings ('Classic ...', '... with Travel Bag') became visible for the first time; the watcher reported them as ev=new with no date, and brand_watch_autoadd treated "no date" as today.
- WHY: autoadd's 10-day cut used `when or today`; a first-seen handle carries no `when`.
- MECHANICAL FIX: autoadd now looks the handle up in config/partner-products-snapshot.json and skips anything the store published (or created) more than 10 days ago. Re-run: 1 real row (Brewtifully), 5 false rows gone. Nothing false reached the page.

## Blog post image fix did not save the first time (Main, caught by site_image_check 2:40pm)
- MISS: in a BLOG POST code block, closing the editor with Escape discards the change (Save stays disabled); on regular pages Escape keeps it. Main clicked Save on a disabled button and moved on.
- MECHANICAL FIX: after any Squarespace code-block edit, read the Save button state (must be enabled) before clicking, and re-run the check that found the problem before calling it done. For blog posts close the editor by clicking outside it, not Escape. Added to site/livepatch/verified-merge-dec03/README.md.

## Main built the same FYM release the Partner coverage task had just shipped (3:30-4:05pm, found at push: non-fast-forward)
- MISS: Main spent a build + gate on 12 partner mats while the Partner coverage owner task shipped 1.25.12 (19 mats, 7 of the same) at ~2:50pm. One job, two owners. Nothing wrong reached the site: Main's push was rejected and the build was dropped.
- WHY: Main's worktree (/home/claude/fsp) was not fetched before starting, and the wake note assigned Main a job the coverage task owns (now that its 'no build workspace' excuse is fixed, it ships).
- MECHANICAL FIX: (1) rule in docs/OVERDUE.md header + here: partner catalog gaps belong to the Partner coverage task; Main brings in only a NEW partner's first whole store and fixes the task when it ships nothing. (2) Before any FYM build: `git -C /home/claude/fsp fetch origin fym-site-preview && git -C /home/claude/fsp log HEAD..FETCH_HEAD --oneline` must print nothing, else rebase first. (3) Left for the coverage task's next run: Let's Mahj On Let's Get Wild! Cheetah / Safari / Safari Border / Zebra, YOLO Pastel Hydrangea Round.

## Brand Watch led with restocks and buried dated launches (Tiffany 4:31pm) + broken image she found on it (4:32pm)
- MISS 1: OMM Clear Acrylic racks (listed 2023) and Sunday Blue Rattan (made Oct 29) led as "New"; Bespoke x Brooks Brothers (Mon 12/7 9am CT), Britt Mills Plumage pre-sale (Mon 10am ET) and Tigre x Scalamandre (Tue 4pm CT) sat in "Coming soon" under undated teasers.
- WHY: the store watcher calls any first-seen listing "New on their site" (and the Dec 5 classifier fix surfaced old listings); the page ranked sections by recency and brands by tier, not by urgency; there was no section for dated launches; restocks sat inside Today / Just dropped.
- FIX (scripts/site_brand_watch.py): new top section "On the calendar" (every launch / pre-sale / reveal in the next 7 days, soonest date + time first); Today and New this week exclude restocks and rank by how big the news is (tile sets > mats > racks > accessories, photo first) instead of brand tier; a watcher-written "New on their site" line whose store listing was created or published more than 21 days before we found it counts as a restock; restocks move to a "Back in stock" section at the very bottom; Coming soon sorts dated and "this week / pre-order" items first.
- MISS 2: Charleston Apres Ski card image was a repo path ('assets/...'), which the browser resolved against mahjmatchmaker.com: broken box. site_image_check said PASS because (a) it skipped any src not starting with http and (b) it never read the block the page swaps in at run time from live.json.
- FIX: builder pins repo-path images to jsDelivr (refuses an uncommitted path); site_brand_watch_publish.py refuses to publish if any card image is not https + 200; site_image_check now resolves relative srcs and reads the live Brand Watch block. Re-run 4:45pm: 0 broken on 145 pages (live block included).
- Still not covered by the image check: Find Your Mat-ch (its own gate checks photos) and album/match-card artifacts outside the sitemap.

## HQ Money showed Bam Bird as 5 orders / $33.30 / $6.66 per order with no ask for her screenshots (Tiffany Dec 5 8:32pm: "If Bam Bird needs screenshots then why doesn't HQ say it?")
- Miss: Bam Bird's row had 4 of 5 amounts unknown but no `unknown` field, so HQ printed $33.30 over 5 orders and a false $6.66 per order, with no '+4?'. Splash showed '? (1)' only because its commission was null. And no ask for her screenshots was on hq/now; Main had only said it in chat.
- Why it got through: the sales check wrote missing[] but the HQ table reads brand.unknown; nothing checked the two agree. Nothing required an HQ ask for a brand with unknown amounts.
- Mechanical fix: scripts/checks/money_check_gate.py now FAILS when a missing[] brand's row has a commission total but no `unknown`, and (with --hq-now) when no ten/vip ask names the brand. Money doc v8 + hq/now ten item 'money-amounts-bam-splash' written 8:40pm. TODO: the sales-check task prompt should set unknown and the ask itself (needs her Mac approval, already on OVERDUE with the trim).

## HQ Money report table left out brands with no sales (Tiffany Dec 5 8:36pm: "I thought HQ was also supposed to record zeros for brands not selling... mentioned this yesterday")
- Miss: the zero-sale partner list shipped Dec 5 8:36am only in the "How the brands are shifting" card at the bottom of Money. The Affiliate report table at the top (the one she reads) filtered out any brand with 0 orders, so a brand that stopped selling just vanished from it.
- Why it got through: her ask was built into one card, not into the standard for every table; no check lists the Money tab's tables and asks if zeros show.
- Fix: HQ page 8:40pm: the report table now appends every live/approved partner with no sale in the chosen period as 0 orders / $0.00. TODO gate: scripts/checks should load HQ and fail if a live partner is missing from the report table for Today.

## Splash of Color counted as a Dec 5 order that did not exist (Tiffany Dec 5 8:38pm screenshot: newest Splash order is #6507, Dec 1 11:51pm; "I don't see a splash of color from today")
- Miss: the 12:04pm sales check read a 'referral order has been approved' email (10:21am) as a NEW order. It was the approval notice for Dec 1 #6507 ($3.40, now Approved). Four runs carried it as "1 order, amount ?", and Main asked her for a screenshot of a sale that never happened.
- Why it got through: an email-only brand is counted from the email alone, and approval emails look like order emails. Nothing compares the email's order number/date to the day.
- Fix: removed from money/2026-12-05 (sales 26 -> 25, missing empty). Rule for the sales-check task + MONEY-IN-CLOUD.md: an 'approved' / 'paid' email is NOT an order; count an email-only order only if it names an order number created that day; log the number. Needs her Mac approval to put in the task prompt (already on OVERDUE with the trim).

## Dec 5 10:04pm: Google report printed "OMM named 0 of 1" and "OMM not named" alarm from one disputed cloud draw, with 4 of 5 runs blocked (Tiffany: misleading)
- Item fixed: report rule 8 added (docs/reports/GOOGLE-REPORT-RULES.md): blocked = not checked, never a zero or a denominator; OMM cloud line shown as disputed beside her own checks; no OMM alarm from cloud alone.
- Why it got through: the blocked-is-not-a-zero rule existed for the rate lines but not for the per-brand "named X of N" line or the alarm line, and the OMM disputed status lived only in 00p, not in the report rules.
- Mechanical fix: scripts/checks/google_report_gate.py (fails an OMM cloud line without "disputed", a blocked run not labelled "not checked", "named 0 of N" beside a blocked run); the report rules require it before saving. Still open: Duet gl=us + OMM last.

## Beaumont went live with no social kit (Tiffany Dec 5 10:28pm)
- Miss: Beaumont live Dec 3 with no profile carousel, stories, reel or HQ Social card; the gap was on OVERDUE from Dec 4 8:49am ("start now") and sat 37 hours after a 9:35am profile-fill commit.
- Why it got through: album_gate --golive checked slot + profile approval but nothing required the launch kit; the OVERDUE line was never worked first.
- Mechanical fix: album_gate.py golive [10f] now fails without caption, carousel, story and reel cover in assets/social/<set>-launch/.
- Still open: build Beaumont's carousel, stories, reel + cover, HQ Social card (OVERDUE, Main).

## "How did you stop for 37 hours?" (Tiffany Dec 5 10:33pm): Main did not stop; the wake chain dropped her ask
- Fact (list_triggers): wakes fired about every 45 min Dec 4-5. Beaumont's carousel was item 2-3 in the 11:35am, 12:25pm and 1:00pm wakes on Dec 4, then Sweet Jojo onboarding took the 2:13pm wake and Beaumont was in no wake after that.
- Why: each wake wrote the next wake's list from memory; her direct asks had no higher rank than Claude's own lines; OVERDUE has 269 lines and the stop hook showed only the 6 newest; in the Main session the repo hooks (front door, stop hook) are not loaded at all (session starts in /home/claude, settings live in the repo folder).
- Mechanical fix: docs/HER-ASKS.md + scripts/checks/next_job.py (her asks first, oldest first, LATE after 24h); may_i_stop.py refuses the stop while an ask is open; hooks installed at /home/claude/.claude/settings.json (NOT yet seen firing: check the next message); CLAUDE.md rule HER ASKS FIRST.
- Also wrong today: Main told her "nothing flagged it" after reading one OVERDUE line instead of grepping the file.

## NEC tag missed the report table with the $0 brands (Tiffany Dec 5 10:37pm)
- Miss: NEC went on the today list, day table and shift rows; the brand report table (the one listing $0 brands) builds its name cell separately and was skipped.
- Why: the edit was published without opening the page ("not visually verified" was written down and left). Fix: tag added to the report table and LOOKED AT in Chrome (Averill, Bespoke, Bird Bam, Brewtifully, Besties, Noli June, Spools tagged on $0 rows).
- Found while looking: "Brewtifully" (1 sale) and "Brewtifully (Tracy Dawn Brewer)" ($0) are the same brand under two names = a false zero. On HER-ASKS.

## Brand Watch broken Charleston image + plain Averill links stayed on the page (fixed Dec 5 10:57pm)
- Miss: the pasted fallback in Squarespace (what the page shows before/without the live swap, and what Google reads) had a repo-relative image path and plain Averill links; her browser showed that copy at 10:10pm.
- Why: publishes only moved live.json; the fallback was re-pasted by hand "about weekly" and nobody owned it; Main verified the live block and called the image fixed without looking at the page she was looking at.
- Mechanical fix: site_brand_watch_publish.py rebuilds page-block-loader.html on every publish and adds an OVERDUE line to paste it; pasted + saved in Squarespace tonight; public page read back: 0 relative images, every image 200, Averill links carry /discount/MAHJMATCH.

## Merry Merry: a travel-tile album was built and sent for review; step 3b printed one letter per comma (Tiffany Dec 5 11:04-11:08pm)
- Miss 1: the record itself said "travel size" and an album was still built, with Facebook research MISSING. Why: nothing checked tile size before album work. Fix: album_gate [0t] fails any travel/mini set and any CANCELLED record.
- Miss 2: review page step "3b Mat discovery" joined a sentence letter by letter (misses_added was a string, the builder expected a list). Why: nobody looked at the built review page top to bottom. Fix: build_review.py accepts either; Merry Merry's page is not republished (cancelled).
