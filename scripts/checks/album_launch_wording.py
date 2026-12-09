#!/usr/bin/env python3
"""ALBUM PAGES CARRY NO DATES, EVER (Tiffany Dec 9 2026 3:10pm: "No dates on album pages, permanently remove them so we
don't have to keep up with them"). Replaces the Dec 9 'no dated launch wording after launch' check: albums are now undated
from the first build, so nothing has to be cleaned up after launch.

FAILS on any of these in an album page's visible text, SEO/OG description, or FAQ/schema text:
  a date (Nov 11, 11/26, December 7), a year (2026), a weekday tied to a launch, launch/preorder-opens wording,
  "available now" / "out now" / "new album" pills, the mm3-launch pill element, a dated kicker ("Holiday 2026").
Set names that contain a date or year (e.g. "December 1994") are allowed. Shop links (URLs) are ignored.
Reads every album page in site/livepatch/album-fym-link/footer-injection.html's map + /holiday-mahjong-matches, live.
Usage: python3 scripts/checks/album_launch_wording.py"""
import re, json, subprocess, sys, os, html as H
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
inj = open(os.path.join(REPO, 'site/livepatch/album-fym-link/footer-injection.html')).read()
paths = list(json.loads(re.search(r'var M=(\{.*?\});', inj).group(1)).keys()) + ['/holiday-mahjong-matches']
ALLOW = re.compile(r'December 1994|Shop button are available now|today[\u2019\']s|for my purposes today', re.I)  # set names + evergreen lines (not dates)
MON = r'(jan(uary)?|feb(ruary)?|mar(ch)?|apr(il)?|june?|july?|aug(ust)?|sept?(ember)?|oct(ober)?|nov(ember)?|dec(ember)?)'
PAT = re.compile(
    r'\b' + MON + r'\.? \d{1,2}(st|nd|rd|th)?\b'          # Nov 11, December 7th
    r'|\b\d{1,2}(st|nd|rd|th)? ' + MON + r'\b'             # 11 November
    r'|\b20(2[4-9]|3\d)\b'                                  # a year
    r'|\b(1[0-2]|0?[1-9])/(3[01]|[12]\d|0?[1-9])(/\d{2,4})?\b'  # 11/26
    r'|launch(es|ed|ing)? (on |this |next )?(mon|tue|wed|thu|fri|sat|sun|today|tomorrow|' + MON + r'|\d)'
    r'|pre-?orders? (open|opens|opened|start|starts)|opens? for pre-?order'
    r'|\bavailable now\b|\bout now\b|\bnow available\b|\bnew album\b|\bjust (launched|dropped|released)\b'
    r'|\b(this|next|last) (week|weekend|month)\b|\b(today|tomorrow|tonight)\b', re.I)
fails = []
for p in paths:
    h = subprocess.run(['curl', '-sL', '--max-time', '30', 'https://www.mahjmatchmaker.com' + p], capture_output=True, text=True).stdout
    if not h:
        fails.append(f'{p}: page did not load'); continue
    parts = []
    if 'class="mm3-launch"' in h:
        fails.append(f'{p}: launch pill (mm3-launch) on the page'); continue
    parts += [('description', H.unescape(x)) for x in re.findall(r'<meta name="description" content="([^"]*)"', h)]
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        if any(k in blk for k in ('"FAQPage"', '"ItemList"', '"CollectionPage"', 'Article')):
            parts.append(('schema', re.sub(r'"(date\w*|url|@id|image|sameAs|item)"\s*:\s*"[^"]*"', '', blk)))
    body = re.sub(r'<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>', ' ', h, flags=re.S)
    m = re.search(r'<main.*?</main>', body, re.S)
    parts.append(('page', ' '.join(H.unescape(re.sub(r'<[^>]+>', ' ', m.group(0) if m else body)).split())))
    for where, txt in parts:
        txt = re.sub(r'https?://\S+', ' ', txt)
        hit = next((mm for mm in PAT.finditer(txt) if not ALLOW.search(txt[max(0, mm.start() - 25):mm.end() + 15])), None)
        if hit:
            fails.append(f'{p} ({where}): ...{" ".join(txt[max(0, hit.start() - 50):hit.end() + 30].split())}...')
            break
print(('FAIL album_no_dates (%d):\n  ' % len(fails) + '\n  '.join(fails)) if fails else f'PASS album_no_dates: {len(paths)} album pages, no dates or launch wording anywhere')
sys.exit(1 if fails else 0)
