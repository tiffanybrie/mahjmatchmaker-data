#!/usr/bin/env python3
"""Fails a Google report that breaks the blocked-check rules (GOOGLE-REPORT-RULES.md rule 8).
Usage: google_report_gate.py docs/reports/google-revenue/<date>.md
 1. An 'OMM named 0 of N' / 'OMM not named' line must say 'disputed' (cloud OMM is a disputed vantage).
 2. A line that mentions a blocked run (reCAPTCHA / unusual traffic / bot check) must say 'not checked'.
 3. Any 'named 0 of N' where the same report says a run was blocked must say 'not checked' or 'disputed' on that line."""
import re, sys
p = sys.argv[1]; bad = []
text = open(p, encoding="utf-8").read(); blocked = re.search(r"recaptcha|unusual.traffic|bot check", text, re.I)
for i, ln in enumerate(text.splitlines(), 1):
    l = ln.lower()
    if re.search(r"(oh my mahjong|\bomm\b)[^.\n]{0,80}(named 0 of|not named)", l) and "disputed" not in l:
        bad.append((i, "OMM cloud line without 'disputed'", ln[:140]))
    if re.search(r"recaptcha|unusual.traffic|bot check", l) and "not checked" not in l:
        bad.append((i, "blocked run not labelled 'not checked'", ln[:140]))
    if blocked and re.search(r"named 0 of \d+", l) and "not checked" not in l and "disputed" not in l:
        bad.append((i, "'named 0 of N' with a blocked run in the report", ln[:140]))
for i, why, ln in bad: print(f"FAIL line {i}: {why}: {ln}")
print("PASS" if not bad else f"{len(bad)} problem(s)"); sys.exit(1 if bad else 0)
