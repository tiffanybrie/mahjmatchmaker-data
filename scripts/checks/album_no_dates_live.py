#!/usr/bin/env python3
"""ALBUM PAGES CARRY NO DATE, LIVE (Tiffany Dec 9 3:10pm, "permanently"; found Dec 18: Juniper still said
"Launches Wed 11/11" and Sadie Jane "Launches Wed 11/25 · 11am ET", pill + 4 sentences each, five weeks old).
Reads every live album page linked from /mahjong-tile-matches (plus the Holiday and Masculine pages).
FAIL on a launch pill, a month + day, a weekday or launch word + short date (11/25), or a year, in the page's
main text, its FAQ data or its title/description. Exit 1 on FAIL; a page that cannot be read is not a pass.
usage: album_no_dates_live.py"""
import re, sys, html, random, urllib.request
from concurrent.futures import ThreadPoolExecutor
SITE = "https://www.mahjmatchmaker.com"
M = r'Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?'
PATS = [re.compile(r'\b(?:' + M + r')\.? \d{1,2}(?:st|nd|rd|th)?\b'),
        re.compile(r'(?i)\b(?:launch(?:es|ed|ing)?|drops?|arriv\w+|pre-?orders?|restock\w*|available|coming|live)\b[^<>]{0,40}\b\d{1,2}/\d{1,2}\b'),
        re.compile(r'\b(?:Mon|Tue|Tues|Wed|Thu|Thur|Fri|Sat|Sun)[a-z]*\.?,? \d{1,2}/\d{1,2}\b'),
        re.compile(r'mm3-launch">[^<]+<'), re.compile(r'\b20(?:2[5-9]|3\d)\b'),
        # EVERGREEN (Tiffany Dec 18 5:45am: "they need to be evergreen. You don't write them with launch notes because
        # you're not going to remember to go back and change them"): no launch / drop / pre-order / restock timing words at all.
        re.compile(r'(?i)\b(?:launch(?:es|ed|ing)?|pre-?orders?|preorder\w*|sneak peek|coming soon|(?:drops?|dropping|arriv(?:es|ing)|restocks?|restocking) (?:on |this |next )?(?:mon|tue|wed|thu|fri|sat|sun|\d)\w*|plan (?:her|his|your|their) (?:table|mat) now)\b')]
# Her own takes are left alone ("latest mat drop", "releasing again soon" are her words, not launch notes).
def get(path):
    try:
        return urllib.request.urlopen(urllib.request.Request(SITE + path + "?nd=" + str(random.randint(1, 10**9)), headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read().decode("utf-8", "ignore")
    except Exception as e:
        return None
hub = get("/mahjong-tile-matches")
if not hub: print("album_no_dates_live: NOT READ (albums page). Not a pass."); sys.exit(2)
pages = sorted(set(re.findall(r'href="(/[a-z0-9-]+-mahjong-tile-matches)"', hub)) | {"/holiday-mahjong-matches"})
def scan(p):
    t = get(p)
    if t is None: return p, None
    i, j = t.find('<main'), t.find('</main>')
    body = re.sub(r'(?s)<script(?![^>]*ld\+json)[^>]*>.*?</script>|<style.*?</style>|<!--.*?-->', ' ', t[i:j] if i > 0 else t)
    raw = ' '.join(m.group(0) for m in PATS[3].finditer(body))
    text = html.unescape(re.sub(r'<(?!script)[^>]+>', ' ', body)) + ' ' + ' '.join(re.findall(r'<meta[^>]+(?:name="description"|property="og:description"|property="og:title")[^>]*>|<title>[^<]*</title>', t)) + ' ' + raw
    hits = [re.sub(r'\s+', ' ', text[max(0, m.start() - 40):m.end() + 20]).strip() for q in PATS for m in q.finditer(text)]
    return p, [h for h in hits if 'mahjmatchmaker-data@' not in h]
with ThreadPoolExecutor(8) as ex: res = list(ex.map(scan, pages))
unread = [p for p, h in res if h is None]; bad = [(p, h) for p, h in res if h]
if bad:
    print("album_no_dates_live: FAIL, %d album page(s) carry a date or launch note:" % len(bad))
    for p, h in bad[:12]: print("  %s: %s" % (p, " | ".join(h[:3])[:260]))
    print("  Fix: remove it in the page's code block (Main, her Chrome). Album pages never carry dates."); sys.exit(1)
if unread: print("album_no_dates_live: NOT READ (%d of %d pages: %s). Not a pass." % (len(unread), len(pages), ", ".join(unread[:4]))); sys.exit(2)
print("album_no_dates_live: PASS (%d live album pages, no date, launch pill or year)" % len(pages))
