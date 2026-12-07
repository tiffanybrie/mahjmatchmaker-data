"""Before a Mat Gallery block is pasted: its rows URL must answer 200 with JSON (Dec 6 9:15pm: block v125-14 went live pointing at a
data commit jsDelivr answered 403 'Package size exceeded', and the live gallery said 'The mats did not load'). Retries 3x.
Usage: python3 scripts/checks/gallery_block_urls.py [block html]  (default site/livepatch/matgallery/matgallery-v6.html); exit 1 = do not paste"""
import re, sys, json, time, urllib.request
p = sys.argv[1] if len(sys.argv) > 1 else 'site/livepatch/matgallery/matgallery-v6.html'
h = open(p).read(); us = sorted(set(re.findall(r'https://cdn\.jsdelivr\.net/gh/[^"\'\s]+/data/[^"\'\s]+\.json', h)))
bad = []
for u in us:
    ok = False
    for _ in range(3):
        try:
            r = urllib.request.urlopen(u, timeout=30); json.loads(r.read()); ok = True; break
        except Exception as e: err = str(e); time.sleep(5)
    if not ok: bad.append((u, err))
for u, e in bad: print('FAIL', u, e)
print('gallery block data urls:', len(us), 'checked,', len(bad), 'failing'); sys.exit(1 if bad or not us else 0)
