# System failures, Dec 12 2026

## Table view walls never finished (found Dec 11 by the backs audit; 303 of 388 live sets flat or tiny)
- Miss: the Nov 30 list was about half fixed; Dec 1 "Round 2" was never built; every brand onboarded after Dec 2 went in with flat walls, although the Dec 1 onboarding rule said backs go in the same run.
- Why it got through: the rule was a line in a doc. No gate read D.tv.backs, so a flat colour passed every release. The audit was the first count.
- Mechanical fix: fym_gate [177] (scripts/checks/fym_backs_check.py) fails on flat, tiny, missing or unreadable walls unless there is an exception with a reason. The Dec 12 backlog of 303 is frozen and may only shrink. Tested: PASS on live 1.25.21 and staged 1.25.22 (110 real, 25 Maven now real); FAIL on an added flat set, a one-word reason, and a backlog entry dated after the freeze. The step is now in her onboarding Google Doc. scripts/rebuild/backs_ledger.py tracks the backlog per brand from the LIVE build, with a 48h stall alarm (selftest PASS). Plan: docs/fym/BACKS-BACKLOG-PLAN.md (starts Sun Dec 13 10am ET).

## Mah Jongg Maven not in FYM for 10 months; "every brand is in" answered from lists
- Miss: Maven (partner since Jan 23; her Nov 11 decision to bring the sets in) was missing from the FYM brand grid until she found it on Dec 11.
- Why it got through: partner_coverage compared the store with a config list (fym-items-index.json), not the live build. The harvest reads Shopify only. The gap line sat in partner-coverage-state.json with no owner and no clock.
- Mechanical fix: scripts/rebuild/partner_fym_live.py reads the LIVE build, the live codes page and the snapshot every sweep, and gives every gap a row with first_seen, owner and due. It alarms (front door → HQ item + push) when a partner has nothing live, a gap is unowned for more than 48h, an owned gap is past due, or a source can't be read. Tested on the live data plus a forced 73h unowned gap, a past-due owned gap and an unreadable page: all three alarm. Report: docs/partners/FYM-LIVE-AUDIT-2026-12-12.md.
