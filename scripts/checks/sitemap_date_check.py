#!/usr/bin/env python3
"""Sitemap vs page date check (Tiffany Dec 3 2026 5:04am: the sitemap mismatch was found Nov 18-19 and then forgotten).
For every *-discount-code page in the live sitemap: compare the sitemap <lastmod> with the page's own JSON-LD dateModified.
FAIL lines = pages whose sitemap date is OLDER than the page's own date by more than 1 day.
Usage: sitemap_date_check.py [--top]   (--top = only the 10 money brands + hub)"""
import re, sys, urllib.request, datetime
UA = {"User-Agent": "Mozilla/5.0 (Macintosh) Chrome/131"}
TOP = ["oh-my-mahjong", "bam-bird", "miss-mahjong", "my-fair", "anders-ruff", "mini-mahjer", "peace-love", "hip-hip", "mahj-mood", "virora", "mahjong-discount-codes"]
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode("utf8", "ignore")
sm = get("https://www.mahjmatchmaker.com/sitemap.xml")
rows = []
for x in re.findall(r"<url>(.*?)</url>", sm, re.S):
    loc = re.search(r"<loc>(.*?)</loc>", x).group(1)
    if "discount-code" not in loc: continue
    if "--top" in sys.argv and not any(t in loc for t in TOP): continue
    lm = re.search(r"<lastmod>(.*?)</lastmod>", x)
    rows.append((loc, lm.group(1) if lm else None))
bad = 0
for loc, lm in rows:
    try:
        page = get(loc)
    except Exception as e:
        print("NOT READ", loc, e); continue
    m = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)', page)
    dm = m.group(1) if m else None
    if lm and dm:
        gap = (datetime.date.fromisoformat(dm) - datetime.date.fromisoformat(lm[:10])).days
        if gap > 1:
            bad += 1
            print(f"FAIL sitemap {lm[:10]} is {gap} days behind page {dm}: {loc.split('.com')[1]}")
print(f"sitemap_date_check: {len(rows)} code pages, {bad} with a sitemap date behind the page date")
sys.exit(1 if bad else 0)
