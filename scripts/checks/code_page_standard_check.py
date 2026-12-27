#!/usr/bin/env python3
"""ONE STANDARD FOR EVERY CODE PAGE (Tiffany Dec 3 2026 5:49am: "We have one uniform approach to Google SEO across all
partner brands. The things we learn apply to all of them. And of course, it applies to new ones.")
Reads every *-discount-code page in the live sitemap and FAILS a page when any of these is missing:
  box      a pink code box (div.perk) near the top
  merged   ONE sentence in the box holding brand + "discount code" + MAHJMATCH + offer + "verified <Month D, YYYY>"
           (exception: config no_visible_code brands, e.g. Tigre de Tartan: verified date required, code not shown)
  faq      a visible FAQ answer with "verified <date>"
  desc     the SEO description with "verified <date>"
  schema   JSON-LD dateModified + FAQPage
  agree    every date found in those spots is the same day
Usage: code_page_standard_check.py [--json out.json]   exit 1 if any page fails."""
import re, sys, json, html, time, urllib.request, urllib.error, datetime
UA={"User-Agent":"Mozilla/5.0 (Macintosh) Chrome/131"}
NO_VISIBLE_CODE=()   # TdT shows the code as text from Dec 3 2026 (Tiffany 5:57am)
SKIP=("mahjong-discount-codes","sunday-mahjong-discount-code")  # the hub has its own check; Sunday is not a partner (Tiffany Dec 14 9:21am), its page stays as it is
MON="January February March April May June July August September October November December".split()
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
def day(s):
    m=re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2}), (\d{4})",s)
    if not m: return None
    return "%s-%02d-%02d"%(m.group(3),[x[:3] for x in MON].index(m.group(1))+1,int(m.group(2)))
sm=get("https://www.mahjmatchmaker.com/sitemap.xml")
locs=[l for l in re.findall(r"<loc>(.*?)</loc>",sm) if "discount-code" in l and not any(l.endswith(s) for s in SKIP)]
res=[]; bad=0
for l in sorted(locs):
    slug=l.split(".com/")[1]; miss=[]; dates=set()
    try: s=get(l)
    except Exception as e: res.append({"slug":slug,"missing":["NOT READ"]}); bad+=1; continue
    m=re.search(r'<div class="perk[^"]*"[^>]*>(.*?)<a class="btn"',s,re.S)
    if not m: miss.append("box")
    else:
        ps=[html.unescape(re.sub(r"<[^>]+>"," ",p)) for p in re.findall(r"<p[^>]*>.*?</p>",m.group(1),re.S)]
        ok=False
        for p in ps:
            d=day(p) if re.search(r"verified",p,re.I) else None
            if d and (("MAHJMATCH" in p and re.search(r"discount( and promo)? code",p,re.I)) or any(x in slug for x in NO_VISIBLE_CODE)):
                ok=True; dates.add(d)
        if not ok: miss.append("merged")
    faq=re.search(r'id="faq".*?</section>|<details>.*?</details>',s,re.S)
    fd=[day(x) for x in re.findall(r"verified[^<]{0,40}",html.unescape(re.sub(r"<script.*?</script>","",s,flags=re.S)),re.I)]
    fq=re.findall(r"<details>.*?</details>",s,re.S)
    fqd=[day(html.unescape(re.sub(r"<[^>]+>"," ",x))) for x in fq if re.search(r"verified",x,re.I)]
    fqd=[x for x in fqd if x]
    if not fqd: miss.append("faq")
    dates|=set(fqd)
    dm=re.search(r'<meta name="description" content="([^"]*)"',s)
    dd=day(html.unescape(dm.group(1))) if dm and re.search("verified",dm.group(1),re.I) else None
    if not dd: miss.append("desc")
    else: dates.add(dd)
    mod=re.search(r'"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)',s)
    if not mod or "FAQPage" not in s: miss.append("schema")
    if mod: dates.add(mod.group(1))
    if len(dates)>1: miss.append("agree:"+"/".join(sorted(dates)))
    cur=datetime.date.today().strftime("%Y-%m")
    if dates and any(not d.startswith(cur) for d in dates): miss.append("month:"+"/".join(sorted(dates)))
    if miss: bad+=1
    res.append({"slug":slug,"missing":miss,"dates":sorted(dates)})
for r in res:
    if r["missing"]: print("FAIL",r["slug"],"missing:",", ".join(r["missing"]))
print(f"code_page_standard_check: {len(res)} code pages, {bad} not at the standard, {len(res)-bad} at the standard")
if "--json" in sys.argv: json.dump(res,open(sys.argv[sys.argv.index("--json")+1],"w"),indent=1)
sys.exit(1 if bad else 0)
