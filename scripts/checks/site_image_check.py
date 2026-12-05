#!/usr/bin/env python3
"""Site-wide broken image check (Tiffany Nov 30 12:59pm: "Yellow Mountain Imports has a broken image on their brand page header...
I just need you to have a way of knowing if we have broken links... why did the images break in the first place?").
WHY THEY BREAK: brand pages, blog posts and album cards hot-link product photos from the brand's own Shopify CDN. When a brand re-uploads or
edits a product photo, Shopify gives it a new file name (a new _<hash> suffix) and the old URL starts returning 404 (same cause as the Nov 24
Sadie Jane photo on Brand Watch, gate [7]). Nothing on our side changes, so nobody notices until a person visits.
WHAT THIS DOES: reads every page in the sitemap, checks every <img> (status 200), and for a broken Shopify product photo next to a
/products/<handle> link prints the brand's CURRENT first photo for that product, so the fix is a one-line swap.
usage: python3 scripts/checks/site_image_check.py [--only <path-substring>]   (weekly in the Monday desk cleanup; any FAIL goes to OVERDUE)"""
import re, sys, json, html, subprocess, concurrent.futures as cf
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36'
get = lambda u: subprocess.run(['curl', '-sL', '-A', UA, '--max-time', '25', u], capture_output=True, text=True).stdout
code = lambda u: subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-A', UA, '--max-time', '20', u], capture_output=True, text=True).stdout
pages = sorted(set(re.findall(r'<loc>([^<]+)</loc>', get('https://www.mahjmatchmaker.com/sitemap.xml'))))
if '--only' in sys.argv: pages = [p for p in pages if sys.argv[sys.argv.index('--only') + 1] in p]
seen = {}
def check(u):
    if u not in seen: seen[u] = code(u)
    return seen[u]
out = []
def page(p):
    s = get(p); res = []
    if '/brand-watch' in p:   # Dec 5: the live page swaps in the block named by live.json at run time; curl only sees the pasted fallback
        try: s += get(json.loads(get('https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/partner-catalogs-sqsp/site/livepatch/brand-watch/live.json'))['block'])
        except Exception: res.append(('live.json block unreadable', 0, s))
    for m in re.finditer(r'<img[^>]+?(?:data-src|src)="([^"]+)"', s):
        u = html.unescape(m.group(1))
        if u.startswith('data:') or re.search(r"['+${}()\\s]", u): continue   # JS template strings inside page scripts, not images
        if not u.startswith('http'): u = 'https://www.mahjmatchmaker.com/' + u.lstrip('/')   # Dec 5: a repo path ('assets/...') was skipped and showed broken
        if 'squarespace-cdn' in u or 'static1.squarespace' in u: continue   # our own uploads do not rename
        res.append((u, m.start(), s))
    return p, res
with cf.ThreadPoolExecutor(8) as ex:
    allimgs = list(ex.map(page, pages))
urls = {u for _, L in allimgs for u, _, _ in L}
with cf.ThreadPoolExecutor(16) as ex: list(ex.map(check, urls))
for p, L in allimgs:
    for u, pos, s in L:
        if seen[u] in ('200',): continue
        win = s[max(0, pos - 700):pos + 900]
        m = re.search(r'https://(?:www\.)?([a-z0-9.-]+)/products/([a-z0-9-]+)', win)
        hint = ''
        if m and 'cdn.shopify.com' in u:
            try: hint = ' -> current: ' + json.loads(get(f'https://{m.group(1)}/products/{m.group(2)}.json'))['product']['images'][0]['src'].split('?')[0]
            except Exception: hint = ' -> product gone (retired?)'
        out.append(f'{seen[u]} {p.replace("https://www.mahjmatchmaker.com", "")} | {u[:140]}{hint}')
print('\n'.join(sorted(set(out))) or 'SITE IMAGE CHECK: PASS'); print(f'{len(set(out))} broken image(s) on {len(pages)} pages')
sys.exit(1 if out else 0)
