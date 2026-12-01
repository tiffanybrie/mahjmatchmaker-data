#!/usr/bin/env python3
"""DATE SCAN (Tiffany Dec 1 11:34am: catch EVERY date form, incl. NOV/DEC caps and short forms, before a month roll).
Lists every month-day-year / month-year / ISO date in a live page outside the site-wide header/footer comments.
usage: date_scan.py /slug [/slug...]"""
import re,sys,random,urllib.request,collections
SITEWIDE={'Nov 8 2026','Oct 21 2026','Oct 9, 2026','Oct 21'}
PAT=re.compile(r'(?i)\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2}(?:st|nd|rd|th)?,?\s*(?:20\d\d)?|\b20\d\d-\d\d-\d\d\b|(?i:\b(?:january|february|march|april|june|july|august|september|october|november|december)\s+20\d\d)')
for slug in sys.argv[1:]:
    t=urllib.request.urlopen(urllib.request.Request("https://www.mahjmatchmaker.com"+slug+"?ds="+str(random.randint(1,10**9)),headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read().decode('utf-8','ignore')
    c=collections.Counter(m.group(0).strip() for m in PAT.finditer(t) if m.group(0).strip() not in SITEWIDE)
    desc=(re.search(r'<meta name="description" content="([^"]*)',t) or [0,''])[1]
    print(slug, dict(c), '| meta-desc:', desc[:160])
