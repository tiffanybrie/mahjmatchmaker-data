#!/usr/bin/env python3
"""Every partner with a live code page must be in one Google check group (Tiffany Dec 28 2026 1:52pm: Bloomjong, approved Dec 14, was
never added: "make sure that any new brand makes it into the Google check file"). Compares the live sitemap's *-discount-code pages
with config/google-check-groups.json (mirror of HQ aioCloud/check-groups). FAIL = a page in no group, or in two. Sitemap unreadable =
NOT READ (exit 2), never a pass."""
import json, re, sys, os, collections, random, urllib.request
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
G = json.load(open(R + 'config/google-check-groups.json'))
have = collections.Counter(b for k in ('group1', 'group2', 'wednesday', 'thursday') for b in G[k])
try:
    x = urllib.request.urlopen(urllib.request.Request(f'https://www.mahjmatchmaker.com/sitemap.xml?cb={random.randint(1, 10**9)}', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode()
except Exception as e: print('google_checks_cover_partners: NOT READ, sitemap did not load (', e, ')'); sys.exit(2)
live = set(re.findall(r'mahjmatchmaker\.com/([a-z0-9-]+?)-discount-code(?:-\d+)?<', x))
if len(live) < 30: print(f'google_checks_cover_partners: NOT READ, only {len(live)} code pages in the sitemap'); sys.exit(2)
miss = sorted(live - set(have) - set(G['not_checked'])); two = sorted(b for b, n in have.items() if n > 1); gone = sorted(set(have) - live)
print(f"google_checks_cover_partners: {'FAIL' if miss or two else 'PASS'}: {len(live)} code pages, {len(have)} in a Google check group" + (f"; IN NO GROUP: {', '.join(miss)}" if miss else '') + (f"; in two: {', '.join(two)}" if two else '') + (f"; in a group with no live page: {', '.join(gone)}" if gone else ''))
sys.exit(1 if miss or two else 0)
