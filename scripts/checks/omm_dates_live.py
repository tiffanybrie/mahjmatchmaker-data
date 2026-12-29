#!/usr/bin/env python3
"""Oh My Mahjong code page: EVERY date place says the same day (Tiffany Dec 27 2026 9:53am: the Shop box and a third
box mirror the top verified box "so the verified date is there regardless of which box Google pulls from. Yes it's
another date to edit ... I'm ok with that"). Since the Dec 27 save the page has NINE date places in its code block:
three verified boxes (each a visible long date + a machine date), the first FAQ answer, the same answer in the FAQ
data, and dateModified; plus the SEO description. swap.js (the month roll) only re-dates the TOP box, so this check
exists to catch a save that leaves a lower box, the FAQ or the description on an older day.
One fetch of the live page, signed out. Exit 1 on any mismatch or when the page was not read (not read is not a pass).
Usage: omm_dates_live.py [--file saved.html]"""
import os, re, sys, json, html, time, urllib.request, urllib.error
URL = "https://www.mahjmatchmaker.com/oh-my-mahjong-discount-code"
# LAYOUT NOW LIVE (change this line in the same commit as any layout change): 3 = the Dec 27 morning layout
# (site/livepatch/omm-dec27-faq-up, nine date tokens in the block; live 10:57am-6:29pm Dec 27 and again from 7:00pm,
# clean copy from 7:05pm). 1 = the "Thursday version" (site/livepatch/omm-dec27-thursday-back: one verified box, five
# date tokens in the block; it was live 6:29-7:00pm Dec 27 and was never requested or read by Google).
EXPECT_BOXES = 1
# THE BLOCK NOW LIVE (change this line in the same commit as any save that changes more than the dates). The live page
# must hold this file character for character, dates aside. Added Dec 27 2026 7:10pm: the 7:00pm save left ONE stray
# space inside a styling value ("padding:28p x 36px"), the title box lost its padding for five minutes, and every date
# check passed it. A re-date alone (swap.js, redate_block.py) does not need this line changed: dates are masked.
LIVE_BLOCK = "site/livepatch/omm-dec29-dec7-format/apply-dec7-format-dec29.html"
MON = "January February March April May June July August September October November December".split()
LONG = re.compile(r"(?:%s) \d{1,2}, 20\d\d" % "|".join(MON))
def iso_of(long):
    m, d, y = re.match(r"(\w+) (\d{1,2}), (\d{4})", long).groups()
    return "%s-%02d-%02d" % (y, MON.index(m) + 1, int(d))
try:
    if "--file" in sys.argv:
        s = open(sys.argv[sys.argv.index("--file") + 1], encoding="utf-8", errors="replace").read()
    else:
        for k in range(3):  # retried on HTTP 429: a rate limit is not a failed page
            try:
                s = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (Macintosh) Chrome/131"}), timeout=30).read().decode("utf8", "ignore"); break
            except urllib.error.HTTPError as e:
                if e.code == 429 and k < 2: time.sleep(25 * (k + 1)); continue
                raise
except Exception as e:
    print("omm_dates_live: NOT READ (%s): a page not read is not a pass" % str(e)[:80]); sys.exit(1)
bad = []
longs = LONG.findall(s)
days = sorted(set(longs))
boxes = re.findall(r'discount code:</strong>.{0,160}?verified <time datetime="(\d{4}-\d\d-\d\d)">([^<]+)</time>\. A thank-you for Mahj Matchmaker readers\.', s, re.S)
times = re.findall(r'<time datetime="(\d{4}-\d\d-\d\d)">([^<]+)</time>', s)
dm = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)', s)
desc = re.search(r'<meta name="description" content="([^"]*)"', s)
desc_day = LONG.search(html.unescape(desc.group(1))) if desc else None
vis = re.search(r"<summary>Is there an Oh My Mahjong discount code\?</summary>\s*<p>(.*?)</p>", s, re.S)
vis_day = LONG.search(vis.group(1)) if vis else None
sch_day = None
for blob in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', s, re.S):
    try: j = json.loads(blob)
    except Exception: continue
    stack = [j]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            if o.get("@type") == "Question" and o.get("name") == "Is there an Oh My Mahjong discount code?":
                m = LONG.search(o.get("acceptedAnswer", {}).get("text", "")); sch_day = m.group(0) if m else None
            stack.extend(o.values())
        elif isinstance(o, list): stack.extend(o)
if len(days) != 1: bad.append("page carries %d different days: %s" % (len(days), ", ".join(days) or "none"))
day = max(days, key=longs.count) if days else None  # the day most places carry; the odd ones out are what gets reported
if len(boxes) != EXPECT_BOXES: bad.append("%d verified box(es) found, %d expected for the layout now live" % (len(boxes), EXPECT_BOXES))
if len(times) != len(boxes): bad.append("%d <time> tags vs %d verified boxes" % (len(times), len(boxes)))
if day:
    want = iso_of(day)
    for n, (i, l) in enumerate(times, 1):
        if l != day or i != want: bad.append("box %d says %s / %s" % (n, l, i))
    if not dm or dm.group(1) != want: bad.append("dateModified is %s" % (dm.group(1) if dm else "missing"))
    if not vis_day or vis_day.group(0) != day: bad.append("first FAQ answer says %s" % (vis_day.group(0) if vis_day else "no date"))
    if sch_day != day: bad.append("FAQ data answer says %s" % (sch_day or "no date"))
    if not desc_day or desc_day.group(0) != day: bad.append("SEO description says %s" % (desc_day.group(0) if desc_day else "no date"))
isos = sorted(set(re.findall(r"20\d\d-\d\d-\d\d", s)))
if day and isos != [iso_of(day)]: bad.append("machine dates on page: %s" % ", ".join(isos))
def _mask(t):
    return re.sub(r"20\d\d-\d\d-\d\d", "<ISO>", LONG.sub("<DAY>", t))
_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    _blk = open(os.path.join(_root, LIVE_BLOCK), encoding="utf-8").read()
except Exception:
    _blk = None; bad.append("block file not read: %s" % LIVE_BLOCK)
whole = False
if _blk:
    mb, ms = _mask(_blk), _mask(s)
    whole = mb in ms
    if not whole:
        i = ms.find(mb[:120])
        if i < 0:
            bad.append("the live page does not hold %s at all (another block is live: point LIVE_BLOCK at it in the same commit as the save)" % LIVE_BLOCK)
        else:
            n = 0
            while n < len(mb) and i + n < len(ms) and ms[i + n] == mb[n]: n += 1
            bad.append("live block differs from %s at character %d: live has %r where the file has %r (a stray character from the editor; re-apply the block)" % (LIVE_BLOCK, n, ms[i + n - 14:i + n + 14], mb[n - 14:n + 14]))
if bad:
    print("omm_dates_live: FAIL " + "; ".join(bad)); sys.exit(1)
print("omm_dates_live: PASS every date place says %s (%d verified boxes, first FAQ answer, FAQ data, dateModified, SEO description; long form x%d, machine form x%d); live block = %s character for character" % (day, len(boxes), len(longs), len(re.findall(r"20\d\d-\d\d-\d\d", s)), LIVE_BLOCK.split("/")[-2] + "/" + LIVE_BLOCK.split("/")[-1]))
