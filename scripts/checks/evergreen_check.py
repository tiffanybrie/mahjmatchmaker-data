#!/usr/bin/env python3
"""EVERGREEN CHECK (Tiffany Dec 2 8:49pm: "Their brand page should be evergreen. We don't want dates and things that could
mess us up or look out of date for Google. That kind of information would belong on Brand Watch").
Scans every live brand discount-code page (hub /mahjong-discount-codes links) for stock/launch/date-bound wording:
restock, arriving, back in stock, sold out, pre-order ships, launching, coming soon, "mid-November" etc. The page's own
'verified <date>' line is allowed (the month roll keeps it current). Prints FAIL lines; exit 1 on any.
usage: evergreen_check.py [/slug ...]   (no args = every code page on the hub)"""
import re, sys, html, random, urllib.request
UA = {'User-Agent': 'Mozilla/5.0'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'ignore')
M = r'(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*'
# Tiffany Dec 2 8:51pm: avoid anything typed by hand that is dated or a stock status and can go out of date; wording that
# stays true ("they sell out, so join the restock list") and anything that updates itself from the store are fine.
BAD = re.compile(r'(?i)(\b(?:early|mid|late)[- ]' + M + r'\b|\barriv(?:ing|es)\b|\bcoming soon\b|\bsold out for now\b|\((?:sold out|pre-?order)\)|\bon pre-?order\b|\bships? (?:in |by |around )?(?:early |mid |late )?' + M + r'\b|\bshipping (?:early |mid |late )?' + M + r'\b|\b(?:spring|summer|fall|winter|holiday) 20\d\d\b|\bthis (?:week|weekend|month)\b|\bback in stock\b(?! alert))')
slugs = sys.argv[1:] or sorted(set(re.findall(r'href="(/[a-z0-9-]+-discount-code)"', get('https://www.mahjmatchmaker.com/mahjong-discount-codes'))))
bad = 0
for s in slugs:
    t = get(f'https://www.mahjmatchmaker.com{s}?e={random.randint(1, 10**9)}')
    t = re.sub(r'(?s)<header.*?</header>|<footer.*?</footer>|<script(?![^>]*ld\+json).*?</script>|<style.*?</style>', ' ', t)
    txt = html.unescape(re.sub(r'<[^>]+>', ' ', t)); txt = re.sub(r'\s+', ' ', txt)
    hits = sorted({m.group(0) for m in BAD.finditer(txt)})
    if hits:
        bad += 1
        ctx = [txt[max(0, m.start() - 60):m.end() + 40] for m in BAD.finditer(txt)][:3]
        print(f'FAIL {s}: {hits} | e.g. ' + ' || '.join(ctx))
print(f'evergreen_check: {len(slugs)} pages, {bad} with dated stock/launch wording')
sys.exit(1 if bad else 0)
