#!/usr/bin/env python3
"""Sitemap vs page date check (Tiffany Dec 3 2026 5:04am: the sitemap mismatch was found Nov 18-19 and then forgotten).
For every *-discount-code page in the live sitemap: compare the sitemap <lastmod> with the page's own JSON-LD dateModified.
FAIL lines = pages whose sitemap date is OLDER than the page's own date by more than 1 day,
OR NEWER by more than 1 day (added Dec 26 2026: a save that leaves the page's dates alone moves the sitemap ahead of the
page, the mismatch Tiffany caught Dec 3; the old check let that direction through).
Usage: sitemap_date_check.py [--top]   (--top = only the 10 money brands + hub)"""
import re, sys, time, urllib.request, urllib.error, datetime
UA = {"User-Agent": "Mozilla/5.0 (Macintosh) Chrome/131"}
TOP = ["oh-my-mahjong", "bam-bird", "miss-mahjong", "my-fair", "anders-ruff", "mini-mahjer", "peace-love", "hip-hip", "mahj-mood", "virora", "mahjong-discount-codes"]
def get(u, tries=3):
    """Paced, and retried on HTTP 429 (Dec 27 2026: bursts of page reads got rate-limited and came back NOT READ)."""
    for k in range(tries):
        try:
            time.sleep(1.2)
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode("utf8", "ignore")
        except urllib.error.HTTPError as e:
            if e.code == 429 and k < tries - 1:
                time.sleep(25 * (k + 1)); continue
            raise
sm = get("https://www.mahjmatchmaker.com/sitemap.xml")
rows = []
for x in re.findall(r"<url>(.*?)</url>", sm, re.S):
    loc = re.search(r"<loc>(.*?)</loc>", x).group(1)
    if "discount-code" not in loc: continue
    if "--top" in sys.argv and not any(t in loc for t in TOP): continue
    lm = re.search(r"<lastmod>(.*?)</lastmod>", x)
    rows.append((loc, lm.group(1) if lm else None))
bad = 0
notread = 0
for loc, lm in rows:
    try:
        page = get(loc)
    except Exception as e:
        print("NOT READ", loc, e); notread += 1; continue
    m = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)', page)
    dm = m.group(1) if m else None
    if lm and dm:
        gap = (datetime.date.fromisoformat(dm) - datetime.date.fromisoformat(lm[:10])).days
        if gap > 1:
            bad += 1
            print(f"FAIL sitemap {lm[:10]} is {gap} days behind page {dm}: {loc.split('.com')[1]}")
        elif gap < -1:
            bad += 1
            print(f"FAIL sitemap {lm[:10]} is {-gap} days AHEAD of page {dm}: {loc.split('.com')[1]}")
print(f"sitemap_date_check: {len(rows)} code pages, {bad} with a sitemap date more than 1 day off the page date (either direction), {notread} NOT READ (a page not read is not a pass)")
sys.exit(1 if (bad or notread) else 0)
