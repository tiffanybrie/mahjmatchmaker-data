#!/usr/bin/env python3
"""Blog stock check (Tiffany Nov 30 12:53pm: the men's post still sold the retired OMM Cognac mat. "You really don't want to feature
retired items without noting them as retired and that they can be found secondhand via Facebook groups... We'd rather send them to
[a brand] where they can buy"). Reads every /blog/ post in the sitemap, checks every Shopify product link (/products/<handle>.js),
and lists links whose product is GONE (retired/removed) or sold out, unless the sentence around it already says 'retired' or 'sold out'.
FIX RULE (Tiffany Nov 30 1:10pm): never a blanket delete. Retired = "Retired but worth looking for" section (secondhand via Facebook groups), plus a live alternative; holiday items sold out = usually seasonal ("sold out for now, usually back next season"). Run weekly (Monday desk cleanup) and before any blog publish. usage: python3 scripts/checks/blog_stock_check.py [--post <slug>]"""
import re, sys, json, html, subprocess, concurrent.futures as cf
get = lambda u: subprocess.run(['curl', '-sL', '--max-time', '20', u], capture_output=True, text=True).stdout
posts = sorted(set(re.findall(r'<loc>(https://www\.mahjmatchmaker\.com/blog/[^<]+)</loc>', get('https://www.mahjmatchmaker.com/sitemap.xml'))))
if '--post' in sys.argv: posts = [p for p in posts if p.endswith('/' + sys.argv[sys.argv.index('--post') + 1])]
def prod(u):
    m = re.match(r'https://([^/]+)/(?:[a-z]{2}/)?products/([^/?#]+)', u)
    if not m: return None
    t = get(f'https://{m.group(1)}/products/{m.group(2)}.js')
    try: return 'OK' if json.loads(t)['available'] else 'SOLD OUT'
    except Exception: return 'GONE'
bad = []
for p in posts:
    s = get(p + '?format=json')
    try: b = json.loads(s)['item']['body']
    except Exception: continue
    links = {}
    for m in re.finditer(r'href="(https://[^"]+/products/[^"]+)"', b):
        u = html.unescape(m.group(1)); ctx = re.sub(r'<[^>]+>', ' ', b[m.start():b.find('</li>', m.start()) if '</li>' in b[m.start():m.start() + 1500] else m.start() + 900])
        links.setdefault(u, ctx)
    with cf.ThreadPoolExecutor(10) as ex:
        for (u, ctx), st in zip(links.items(), ex.map(prod, links)):
            if st in ('GONE', 'SOLD OUT') and not re.search(r'retired|sold out', ctx, re.I): bad.append(f'{st:8} {p.rsplit("/",1)[1]} -> {u}')
print('\n'.join(bad) or 'BLOG STOCK CHECK: PASS'); print(f'{len(bad)} problem link(s) in {len(posts)} posts')
sys.exit(1 if bad else 0)
