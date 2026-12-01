# Google & Revenue report: rule changes live HERE, not in the scheduled task

Why (Nov 8 2026): the report's scheduled task (trig_01LZjGfVneN3vKwweVXwbzub) runs on Tiffany's Mac. Her approval to use the Mac covers the task's exact instructions. Editing those instructions from a chat silently voids the approval, and every run after that falls back to cloud-only (no Google searches, no Search Console, no dashboards). That happened Nov 8 (two prompt edits at 1:17pm + 1:23pm), and she only found out because the report kept not showing up.

How it works now:
- The task already reads CLAUDE.md at setup, and CLAUDE.md points here. So any NEW rule for the report is added to this file (dated, with her words), never to the task's instructions.
- Changing the task's schedule or turning it on/off is fine from a chat (that doesn't void the approval).
- If the instructions themselves ever truly must change: do it once, and in the SAME reply tell her "the Google report needs a 30-second re-approve on your Mac: Claude desktop app > Scheduled tasks > Mahj Matchmaker morning Google & Revenue report > approve / Require this computer", plus one HQ Today card. Never edit and say nothing.

Two different ways the report stops (explain them separately):
1. TURNED OFF: her Mac is asleep/closed at 12:13pm ET, so the system switches the task off (reason: computer away). The cloud catch-up task (trig_013ZpyRxFivSKPoYTgSvVBU6, 10:43am / 1:43pm / 5:43pm) turns it back on and retries.
2. RUNS CLOUD-ONLY: the Mac approval is missing (instructions changed). Only she can fix this, on the Mac.

## Rules added after Nov 8 (newest last)
- Nov 9 2026 ~12:15am, Tiffany: "How can you honestly skip them? ... it has a column for every one of those. How do you just, like, not recognize that you didn't run it?" (the Nov 8 re-run checked AI Overview for 38 brands but never ran AI Mode, which docs/REVENUE-WATCH.md has required since Nov 6; the run also started searching before reading the setup docs).
  1. READ FIRST, THEN SEARCH. Read every setup doc the task lists (CLAUDE.md, ANSWERS last 3 days, REVENUE-WATCH fully, NORTH STAR, ai-overview-drop-oct29, RULES-ENFORCEMENT-AUDIT, this file) BEFORE the first browser step. The dailyLog gets a line "Read: <docs>".
  2. EVERY BRAND, EVERY COLUMN: each aiBrands row has overview, namesUs, otherCode, position AND aiMode (same query + &udm=50; AI boxes load late, wait ~5s before reading). A brand not checked gets notChecked: "<reason>" instead, never a silent gap.
  3. GATE: run `python3 scripts/checks/report_complete.py <seo.json>` before writing the seo doc. FAIL = finish the missing columns this run (or mark notChecked with the reason) and re-run. Never write a report that fails it without saying FAIL in the aiSummary.
- Nov 9 2026 ~12:15am, Tiffany: "Do you know where that traffic comes from ... You need to be in Squarespace Analytics." A traffic rise or drop is never explained by a guess. Read Squarespace Analytics > Traffic Sources (daily table: Direct / Search / Social / Email / Referral) for both weeks, plus Search Console Pages + Queries for both weeks, and say which source and which pages moved. Store it in sc.sources.


## AI OVERVIEW SOURCES, EVERY RUN (Tiffany Nov 12 2026 11:27am)
For every brand whose AI Overview does NOT name MAHJMATCH, write down the sources it cites (URL + type: IG reel,
IG /popular/ page, FB group post, Reddit, YouTube Short, codes page, coupon site) and which code each one feeds.
Compare against the brand's history in ALL earlier reports (not just yesterday) and against its sales. The money is
in the AI Overview; AI Mode is the easy one. Example (OMM, Nov 12): docs/google/aio-sources/2026-11-12-oh-my-mahjong.md.
Skip Wren Mats' wrong-code issue (Tiffany: not worth the time).

## AI OVERVIEW AND AI MODE ARE NEVER ONE NUMBER (Tiffany Nov 12 2026 7:58pm + 10:52pm)
The summary line and every table report "AI Overview names MAHJMATCH for X of N" and, separately, "AI Mode: X of N".
Never "AI answers", "Google AI" or any merged count (from Oct 31 the summaries said "AI answers" and the numbers became
untrustworthy). AI Overview first: it is the one that makes money.

## Added Mon Nov 30 2026, 11:50pm (Tiffany: "our sheer number of brands that are selling is down... I don't like seeing that only 9 brands sold... you need to know which [brands] extend their cyber deals... and include those in your Google report")
1. **Brands that sold, every report, near the top:** "Brands that sold yesterday: N of M partners (7-day average X)", with the list of partners that sold and of those that did NOT. Count from HQ money/<date> brands (an order with amount '?' still counts as a brand that sold). Daily dollars alone never stand in for this line. Recent counts: Nov 18 10, Nov 20 12, Nov 26 8, Nov 28 8, Nov 29 7, Nov 30 9.
2. **Brand sales running alongside our code (noted, never an excuse).** Corrected by Tiffany Nov 30 11:53pm: "a deal stack doesn't automatically mean you won't make money. It just means you'll only make money under some circumstances." Example: Oh My Mahjong ran 15% off $250+ all week and was still one of our biggest earners, because orders under $250 still use MAHJMATCH. Read config/brand-watch-curated.json `sales` (not hidden, `ends` >= the report date or no end date) and, for each brand with a live deal, give:
   - the deal and its end date;
   - **when our code still wins**, e.g. "orders under $250" or "mats only; tiles still use MAHJMATCH". Sitewide 20%+ with their own code means it rarely wins;
   - what that brand's sales actually did that day.
   Every brand stays in the Google vs sales read, and none is excused because a sale is on. A brand with a deal that still sells (like OMM) shows our code is in play. A brand whose deal covers every order and that went quiet is the only case where the sale is the likely cause, and the report says how sure that is.
   - Known to run past Cyber Monday (from Brand Watch as of Nov 30): Brewtifully (through Sat 12/12), Let's Be Besties (20% ONEMOREMAT, through Wed 12/2), The Royal Mahjong Society (20%, through Tue 12/1). No end date listed: Sweet Jojo 15%, Let's Mahj On Holiday20, Fait à Main 20% mats, Virora 20%, Splash of Color 15BF. Check each brand's site/email for any "Cyber Week" extension before the report.
3. **A partner that has not sold in 7 days, while CLEAN and named in AI Overview signed out,** gets one line with the likely cause: link route, code, page, stock, or not actually in AI Overview. That's an investigation, not a footnote (docs/REVENUE-WATCH.md).
4. **The summary line always carries the all-brands sweep too** (Tiffany Nov 30 11:52pm: "why were there only 10 brands checked?"). The summary used to quote only the top-10 runs, which hid the once-a-day check of all 40+ partners. Now it gives both: "All partners (11:20 sweep): named for X of Y checked, not named for: <list>" next to the top-10 line. Brands the sweep could not check are listed as "not checked", never as misses.
5. **Use BOTH full sweeps** (Tiffany Dec 1 12:00am: "why doesn't the current Google report have more than a handful of brands... what's the Google plan?"). The cloud checker runs all 40+ partners twice a day: 11:20am and 7:20pm (aioCloud/<date> and <date>-pm). The other six runs (7:20, 9:20am, 2:20, 4:20, 6:20, 10:20pm) re-check only the top 10. The report runs before the evening sweep, so it always includes the PREVIOUS evening's full sweep plus that morning's: one table of every partner with its latest checked result, the time of that check, and "not checked" where Google blocked it. No brand is skipped for always showing up.
6. **New partners join the full sweep the day their code page goes live** (Lemondrop and Bird Bam Tiles went live Dec 1: both join from the Dec 1 sweeps). Until the page is live, the report lists them as "no page yet". After that they are checked like everyone else, and they're watched closely for their first 2 weeks.
7. **Steady brands are checked every 3 days, not twice a day** (Tiffany Dec 1 12:48am: brands we always rank for on low-competition searches can be checked every few days to save usage). A brand moves to the 3-day list only when ALL of these hold: named in AI Overview signed out in every checked run for the last 7 days; not a top-10 money brand (AIO_TOP); not in its first 2 weeks as a partner; its sales have not dropped week over week (scripts/money/brand_watch.py). It moves back to both daily sweeps the same day any of these breaks (a miss, a blocked check counted as unknown, a sales drop, a code or page change). The list lives in config/aio-steady-brands.json (brand, since, last checked, next due), rebuilt by the checker each day; the report table shows these brands with their last check date and "next check <date>", never as missing.
