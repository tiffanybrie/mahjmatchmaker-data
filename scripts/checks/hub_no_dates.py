#!/usr/bin/env python3
"""CODES LIST PAGE CARRIES NO DATE (Tiffany Dec 3 6:04pm + Dec 4 9:02am; found still there Dec 18, 15 days later).
Reads the LIVE /mahjong-discount-codes page. FAIL if a date shows in what a visitor or Google reads:
visible text (comments, scripts and styles stripped) or any description tag. Exit 1 on FAIL.
usage: hub_no_dates.py"""
import re, sys, random, html, urllib.request
URL = "https://www.mahjmatchmaker.com/mahjong-discount-codes"
PAT = re.compile(r'(?i)\b(?:updated|verified|as of)\b[^.<]{0,40}\b20\d\d\b|\b(?:january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)\.?\s+\d{1,2}(?:st|nd|rd|th)?,?\s+20\d\d\b|\b20\d\d-\d\d-\d\d\b')
try:
    t = urllib.request.urlopen(urllib.request.Request(URL + "?nd=" + str(random.randint(1, 10**9)), headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
except Exception as e:
    print("hub_no_dates: NOT READ (%s). Not a pass." % str(e)[:80]); sys.exit(2)
descs = re.findall(r'<meta[^>]+(?:name|property|itemprop)="(?:description|og:description|twitter:description)"[^>]+content="([^"]*)"', t)
body = re.sub(r'(?s)<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>', ' ', t)
body = html.unescape(re.sub(r'<[^>]+>', ' ', body))
hits = [("description", m.group(0)) for d in descs for m in PAT.finditer(html.unescape(d))] + [("page text", m.group(0)) for m in PAT.finditer(body)]
if hits:
    print("hub_no_dates: FAIL, %d date(s) on the codes list page:" % len(hits))
    for w, h in hits[:10]: print("  %s: %s" % (w, h.strip()))
    print("  Fix: remove it in Squarespace (code block or page SEO description). This page is evergreen.")
    sys.exit(1)
print("hub_no_dates: PASS (no date in the page text or descriptions)")
