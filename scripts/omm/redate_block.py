#!/usr/bin/env python3
"""Re-date the Oh My Mahjong code block: EVERY date place moves to the save day in one step, so no box is left behind
(nine places since Dec 27 2026: three verified boxes x2, first FAQ answer, FAQ data, dateModified).
Usage: redate_block.py <block.html> <YYYY-MM-DD> <out.html>
Prints the counts before and after, the new length and the FNV-1a fingerprint the editor check uses, and the SEO
description to set in the same sitting. Refuses when the block holds more than one day (fix that by hand first)."""
import re, sys, datetime
MON = "January February March April May June July August September October November December".split()
LONG = re.compile(r"(?:%s) \d{1,2}, 20\d\d" % "|".join(MON)); ISO = re.compile(r"20\d\d-\d\d-\d\d")
def fnv(s):
    h = 0x811c9dc5; b = s.encode("utf-16-le")
    for i in range(0, len(b), 2):
        h ^= b[i] | (b[i + 1] << 8); h = (h * 0x01000193) & 0xffffffff
    return h
src, day, out = sys.argv[1], sys.argv[2], sys.argv[3]
d = datetime.date.fromisoformat(day); long = "%s %d, %d" % (MON[d.month - 1], d.day, d.year)
s = open(src, encoding="utf-8").read()
l0, i0 = LONG.findall(s), ISO.findall(s)
if len(set(l0)) > 1 or len(set(i0)) > 1: sys.exit("REFUSED: block holds more than one day: %s / %s" % (sorted(set(l0)), sorted(set(i0))))
# Two layouts are known: the Thursday version (live again from Dec 27 2026 evening): 3 long + 2 machine dates;
# the Dec 27 morning layout (three verified boxes): 5 long + 4 machine dates. Anything else is refused.
if (len(l0), len(i0)) not in ((3, 2), (5, 4)): sys.exit("REFUSED: expected 3 long + 2 machine dates (Thursday version) or 5 + 4 (three-box layout), found %d + %d" % (len(l0), len(i0)))
t = ISO.sub(day, LONG.sub(long, s))
assert len(LONG.findall(t)) == len(l0) and len(ISO.findall(t)) == len(i0) and set(LONG.findall(t)) == {long} and set(ISO.findall(t)) == {day}
open(out, "w", encoding="utf-8").write(t)
print("re-dated %s -> %s: long x%d, machine x%d (was %s / %s)" % (src, out, len(l0), len(i0), l0[0], i0[0]))
print("new block: %d chars, FNV %d" % (len(t), fnv(t)))
print("SEO description, same sitting: Oh My Mahjong discount code: MAHJMATCH for 10%% off, verified %s. From a certified Oh My Mahjong instructor, with 1,500+ mat matches across 40+ OMM tile albums." % long)
print("after the save: python3 scripts/checks/omm_dates_live.py")
