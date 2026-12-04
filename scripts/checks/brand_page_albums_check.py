#!/usr/bin/env python3
"""Every live album must be linked from its brand's code page (Tiffany Dec 3 12:16pm + 9:53pm).
Reads the live sitemap for *-mahjong-tile-matches pages, works out each album's brand from the album
page title, and FAILS for any album whose brand code page has no link to it.
Brand of each album is cached in config/album-brand-pages.json (edit by hand when a title is unclear).
Usage: python3 scripts/checks/brand_page_albums_check.py [--refresh]
"""
import json, re, sys, time, urllib.request, html, os
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131 Safari/537.36"
BASE = "https://www.mahjmatchmaker.com/"
CACHE = "config/album-brand-pages.json"
def get(u, tries=4):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30).read().decode("utf-8", "ignore")
        except Exception as e:
            time.sleep(6 * (i + 1))
    return ""
truth = json.load(open("config/code-truth.json"))
page_brand = truth.get("page_brand", {})          # code page slug -> brand name
brands = sorted(set(page_brand.values()), key=len, reverse=True)
slug_of = {}
for slug, b in page_brand.items():
    slug_of.setdefault(b, slug)
cache = json.load(open(CACHE)) if os.path.exists(CACHE) and "--refresh" not in sys.argv else {}
sm = get(BASE + "sitemap.xml")
EXEMPT_PAGES = {"mahjong-discount-codes", "sunday-mahjong-discount-code"}  # hub is not a brand page; Sunday page retired (becomes a blog article, Dec 3)
codepages = sorted(set(re.findall(r"mahjmatchmaker\.com/([a-z0-9-]*discount-code[a-z0-9-]*)<", sm)) - EXEMPT_PAGES)
albums = sorted(set(re.findall(r"mahjmatchmaker\.com/([a-z0-9-]+-mahjong-tile-matches)<", sm)))
for a in albums:
    if a in cache: continue
    s = get(BASE + a); time.sleep(1.5)
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    title = html.unescape(m.group(1)).strip() if m else ""
    tslug = "-" + re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + "-"
    hit = None
    for c in sorted(codepages, key=len, reverse=True):   # brand name = code page slug minus its suffix
        name = re.sub(r"-(mahjong-)?(discount-code|promo-code).*$", "", c)
        if len(name) > 3 and ("-" + name + "-") in tslug: hit = c; break
    cache[a] = {"brand": hit, "title": title[:120]}
for a in cache:
    if cache[a].get("brand") in EXEMPT_PAGES: cache[a]["brand"] = None
json.dump(cache, open(CACHE, "w"), indent=1, ensure_ascii=False)
need = {}
for a in albums:
    b = cache.get(a, {}).get("brand")
    if b: need.setdefault(b, []).append(a)
fails = []; unknown = [a for a in albums if not cache.get(a, {}).get("brand")]
for b, als in sorted(need.items()):
    slug = b
    s = get(BASE + slug); time.sleep(1.5)
    if not s: fails.append(f"{b}: /{slug} could not be read (NOT CHECKED)"); continue
    miss = [a for a in als if ("/" + a + '"') not in s]
    print(f"{b}: {len(als) - len(miss)} of {len(als)} albums on /{slug}")
    for a in miss: fails.append(f"{b}: /{a} is live but not on /{slug}")
print(f"albums with no brand code page (colour/theme albums are expected here; any other is a gap): {len(unknown)}: {', '.join(unknown)}")
if not need: fails.append("no album could be matched to a code page: the check itself is broken")
import datetime as _dt
def _save(ok):
    os.makedirs("docs/status", exist_ok=True)
    json.dump({"at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="minutes"), "ok": ok, "fails": fails[:20]}, open("docs/status/brand-page-albums.json", "w"), indent=1)
if fails:
    _save(False); print("FAIL"); [print("  " + f) for f in fails]; sys.exit(1)
_save(True); print("PASS")
