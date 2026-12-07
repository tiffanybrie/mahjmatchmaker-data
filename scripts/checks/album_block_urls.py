"""Before an album code block is pasted: every jsDelivr URL in it must answer 200 (Dec 6: Beaumont went live with a 403 mat image,
jsDelivr 'Package size exceeded' on new commits). Retries 3x. Usage: python3 scripts/checks/album_block_urls.py <block.html>; exit 1 = do not paste"""
import re, sys, time, urllib.request, concurrent.futures as cf
h = open(sys.argv[1]).read(); us = sorted(set(re.findall(r'https://cdn\.jsdelivr\.net/gh/[^"\'\s)]+', h)))
def chk(u):
    err = ''
    for _ in range(3):
        try: urllib.request.urlopen(urllib.request.Request(u, method='HEAD'), timeout=30); return None
        except Exception as e: err = str(e); time.sleep(3)
    return (u, err)
bad = [x for x in cf.ThreadPoolExecutor(8).map(chk, us) if x]
for u, e in bad: print('FAIL', u, e)
print('album block cdn urls:', len(us), 'checked,', len(bad), 'failing'); sys.exit(1 if bad or not us else 0)
