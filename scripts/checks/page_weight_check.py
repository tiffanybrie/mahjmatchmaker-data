#!/usr/bin/env python3
"""Page weight check (Tiffany Dec 27 2026 12:21am: "look into the code being so long").
Squarespace prints the site header's menu style settings (data-current-styles) with thousands of spaces of indent,
on some renders and not others. Measured Dec 26-27: home page 1,839,708 chars (1,412,800 of it blank padding);
OMM code page 1,319,282 at 8:52pm Dec 26 and 246,997 an hour later. Googlebot reads only the first 2 MB of a page's HTML
(developers.google.com/search/blog/2026/03/crawler-blog-post), so a page near 2 MB can lose its END (FAQ, FAQ data).
FAIL at 1,500,000 chars. A page that cannot be read is NOT a pass."""
import re, sys, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Macintosh) Chrome/131"}
PAGES = ["", "oh-my-mahjong-discount-code", "mahjong-discount-codes", "bam-bird-boutique-discount-code", "find-your-match"]
LIMIT = 1_500_000
bad = 0
for p in PAGES:
    try:
        t = urllib.request.urlopen(urllib.request.Request("https://www.mahjmatchmaker.com/" + p, headers=UA), timeout=40).read().decode("utf8", "ignore")
    except Exception as e:
        print("NOT READ /" + p, e); bad += 1; continue
    pad = sum(len(m) for m in re.findall(r"[ \t]{20,}", t))
    flag = "FAIL" if len(t) > LIMIT else "ok"
    bad += flag == "FAIL"
    print(f"{flag} /{p or '(home)'}: {len(t):,} chars, {pad:,} blank padding, {round(len(t)/2_000_000*100)}% of Google's 2 MB")
    time.sleep(3)
sys.exit(1 if bad else 0)
