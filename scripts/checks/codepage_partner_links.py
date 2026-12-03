#!/usr/bin/env python3
"""Every partner shop link on a live page must carry her code (Tiffany Dec 3 1:33am: "Everything should go to my code").
Fails on any href to a code-partner Shopify store (config/autoapply-hosts.json 'hosts', plus tigredetartan.com whose
links use the auto-apply route since Oct 30) that is NOT a /discount/MAHJMATCH link.
Why: the OMM code page linked the Tigre Field Bag as a plain /products/ URL (no code applied, no affiliate ref).
Usage: python3 scripts/checks/codepage_partner_links.py [path ...]   no args = hub + every -discount-code page.
Exit 1 on any plain link. Writes docs/status/codepage-partner-links.json."""
import re, sys, json, html, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = __file__.rsplit('/scripts/', 1)[0]
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh) Chrome/131 mm-codelinks'}
SKIP = {'nolijune.com': 'Noli June uses its own nolijune.com/MAHJMATCH link (auto-applies)', 'mahjongco.com': 'Mahjong Co. closed its doors (hub row)'}
hosts = (set(json.load(open(f'{ROOT}/config/autoapply-hosts.json'))['hosts']) | {'tigredetartan.com'}) - set(SKIP)
def get(p):
    return urllib.request.urlopen(urllib.request.Request('https://www.mahjmatchmaker.com' + p, headers=UA), timeout=25).read().decode('utf8', 'ignore')
pages = sys.argv[1:]
if not pages:
    hub = get('/mahjong-discount-codes')
    pages = ['/mahjong-discount-codes'] + sorted(set(re.findall(r'href="(/[a-z0-9-]+-discount-code)"', hub)))
def scan(p):
    try: h = get(p)
    except Exception as e: return p, [f'FETCH FAILED {e}']
    bad = []
    for u in re.findall(r'href="(https?://[^"]+)"', h):
        u = html.unescape(u)
        m = re.match(r'https?://(?:www\.)?([^/]+)(/[^?#]*)?', u)
        if not m or m.group(1) not in hosts: continue
        if '/discount/' in u: continue
        bad.append(u)
    return p, sorted(set(bad))
with ThreadPoolExecutor(8) as ex: res = dict(ex.map(scan, pages))
bad = {p: b for p, b in res.items() if b}
if not sys.argv[1:]: json.dump({'pages': len(pages), 'bad': bad}, open(f'{ROOT}/docs/status/codepage-partner-links.json', 'w'), indent=1)
for p, b in bad.items():
    print(p); [print('   ', u) for u in b]
print(f"{'FAIL' if bad else 'PASS'}: {sum(map(len, bad.values()))} plain partner links on {len(bad)} of {len(pages)} pages")
sys.exit(1 if bad else 0)
