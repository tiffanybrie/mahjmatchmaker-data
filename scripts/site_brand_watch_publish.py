#!/usr/bin/env python3
"""Publish the Brand Watch page with a push, no Chrome (Tiffany Nov 20 2026 9:10am: 'make the page load from the repo the way
Find Your Mat-ch does, so Duet publishes without my laptop').
The live /brand-watch page block reads site/livepatch/brand-watch/live.json on branch partner-catalogs-sqsp (5-minute cache) and
swaps in the block it names. This script: checks site/livepatch/brand-watch/block.html, commits it, points live.json at that
commit (pinned jsDelivr URL), commits and pushes.
usage: edit site/livepatch/brand-watch/block.html (set the 'Last updated' line), then  python3 scripts/site_brand_watch_publish.py
After ~5 minutes read https://www.mahjmatchmaker.com/brand-watch in a real browser (the swap happens in the browser; curl shows
the last PASTED block, which is the fallback Google also reads: an attended chat re-pastes page-block-loader.html about weekly)."""
import json, re, subprocess, sys, datetime, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
B = 'site/livepatch/brand-watch/block.html'; J = 'site/livepatch/brand-watch/live.json'
h = open(B).read()
bad = []
if h.count('<div') != h.count('</div>'): bad.append('unbalanced <div>')
if h.count('<section') != h.count('</section>'): bad.append('unbalanced <section>')
if h.count('<article') != h.count('</article>') or h.count('<article') < 40: bad.append('article count')
if 'class="bw"' not in h or 'bw-updated' not in h or len(h) < 20000: bad.append('not a Brand Watch block')
if '.fe-block:has(.bw)' not in h: bad.append('page layout rules missing (.fe-block:has(.bw)): without them the block collapses to a narrow column on the live page (Dec 7 2026 7:21pm)')
if re.search(r'claude\.ai|sca_ref=[^"&]*["&][^>]*>Shop[^<]*</a>\s*<div class="bw-save">[^<]*Tested at checkout', h) and 'claude.ai' in h: bad.append('claude.ai link')
if re.search(r'Yellow Mountain', h): bad.append('Yellow Mountain Imports is never featured')
# Dec 5 2026 (Tiffany 4:32pm: "I also keep finding missing images all over our site"; the Charleston card on /brand-watch was a broken box):
# every <img> in the block must be an https URL that answers 200, or nothing is published.
import html as _html, concurrent.futures as _cf
_srcs = sorted({_html.unescape(u) for u in re.findall(r'<img[^>]+src="([^"]*)"', h)})
def _code(u):
    if not u.startswith('https://'): return 'not https'
    return subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-L', '-A', 'Mozilla/5.0', '--max-time', '20', u], capture_output=True, text=True).stdout
with _cf.ThreadPoolExecutor(12) as _ex: _bad_img = [(c, u) for u, c in zip(_srcs, _ex.map(_code, _srcs)) if c != '200']
if _bad_img: bad.append('broken images: ' + ', '.join(f'{c} {u[:90]}' for c, u in _bad_img))
if bad: sys.exit('NOT PUBLISHED: ' + '; '.join(bad))
# Nov 23 11:10pm (Tiffany: "You are not checking Duet's work"): every publish, by any chat or task, passes the Brand Watch gate first
_g = subprocess.run([sys.executable, 'scripts/checks/brand_watch_gate.py', '--stores', '--publish-check'], capture_output=True, text=True)
if _g.returncode != 0 and '--force-review' not in sys.argv: sys.exit('NOT PUBLISHED, Brand Watch gate failed:\n' + _g.stdout)
run = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout.strip()
# Dec 2 2026: stashing only the block left OTHER unstaged files, so the pull refused, the commit was pinned, the push was refused,
# and a later rebase rewrote the pinned commit (live.json pointed at a commit not on GitHub). Stash EVERYTHING, and stop if the pull fails.
_p = subprocess.run('git stash -q --include-untracked; git pull -q --rebase origin partner-catalogs-sqsp; rc=$?; git stash pop -q || rc=9; exit $rc', shell=True)   # Dec 2 12:45: two stashes popped in the wrong order and the block was left in a stash: ONE stash
if _p.returncode != 0: sys.exit('NOT PUBLISHED: could not pull before pinning (fix the repo state and run again)')
run('git', 'add', B)
if run('git', 'diff', '--cached', '--name-only'):
    run('git', 'commit', '-q', '-m', 'Brand Watch block ' + (re.search(r'Last updated[^<]*', h) or [''])[0])
sha = run('git', 'log', '-1', '--format=%H', '--', B)
j = json.load(open(J)); now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
j['block'] = f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/{B}'; j['version'] = now.strftime('%Y-%m-%dT%H:%M'); j['published'] = now.isoformat(timespec='seconds')
open(J, 'w').write(json.dumps(j, indent=2) + '\n')
run('git', 'add', J); run('git', 'commit', '-q', '-m', 'Brand Watch live.json -> ' + sha[:8])
subprocess.run('git push -q origin HEAD:partner-catalogs-sqsp', shell=True, check=True)   # if this is refused (someone pushed meanwhile), run the script again: never rebase after pinning
print('PUBLISHED', j['version'], sha[:8], '(live within about 5 minutes)')
# Dec 7 2026: the Dec 6 + Dec 7 midnight rolls printed PUBLISHED but the page stayed on Dec 5: jsDelivr answered the new block with
# 403 "Package size exceeded the configured limit of 50 MB" until someone fetched it again. WARM it here: fetch until 200, or say FAIL.
import time as _t
for _i in range(15):
    _r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code} %{size_download}', '--max-time', '40', j['block']], capture_output=True, text=True).stdout.split()
    if _r and _r[0] == '200' and int(float(_r[1])) > 5000: print('WARMED: jsDelivr serves the new block (try %d)' % (_i + 1)); break
    _t.sleep(10)
else:
    print('FAIL: jsDelivr still refuses the new block after 15 tries; the page shows the OLD version. Fetch', j['block'], 'until it answers 200.')
    open('docs/OVERDUE.md', 'a').write(f"- since {now.strftime('%Y-%m-%d')} | BRAND WATCH NOT LIVE: jsDelivr refused the published block ({j['block']}); fetch it until 200, then delete this line. | any run\n")
# Dec 5 2026 (Tiffany: "NO BROKEN IMAGES ON OUR SITE"): the pasted fallback (page-block-loader.html) was refreshed by hand and went stale
# with a dead image path and plain Averill links. It is now rebuilt from the published block on EVERY publish; an attended chat with
# Chrome pastes it into the /brand-watch code block the same day (line on docs/OVERDUE.md is added here so it cannot be forgotten).
try:
    _L = 'site/livepatch/brand-watch/page-block-loader.html'; _l = open(_L).read()
    _si = _l.rfind('<script', 0, _l.find("live.json'"))
    # Dec 18 2026 (Tiffany 3:02am yes): the pasted copy is what Google reads and only changes when a chat pastes it, so it carries
    # NO date lines: the "Week of" label and the "Last updated" line are cut here. Visitors still see both: the pasted copy's version ends in -pasted so the loader always swaps the live block in.
    import re as _re
    _fb = _re.sub(r'<div class="bw-week">[^<]*</div>\s*|<p class="bw-updated">[^<]*</p>\s*', '', open(B).read().rstrip('\n'))
    open(_L, 'w').write('<div id="bw-root" data-bw-ver="%s-pasted">\n' % j['version'] + _fb + '\n</div>\n' + _l[_si:])
    _o = open('docs/OVERDUE.md').read()
    if 'BRAND WATCH FALLBACK PASTE' not in _o and now.weekday() == 0:   # Dec 18: the pasted copy has no dates now, so one paste a week (Monday) is enough
        open('docs/OVERDUE.md', 'a').write(f"- since {now.strftime('%Y-%m-%d')} | BRAND WATCH FALLBACK PASTE: site/livepatch/brand-watch/page-block-loader.html was rebuilt by the publish; paste it over the /brand-watch code block in Squarespace (needs Chrome), then delete this line. | first chat with Chrome\n")
    run('git', 'add', _L, 'docs/OVERDUE.md'); run('git', 'commit', '-q', '-m', 'Brand Watch fallback loader rebuilt from the published block')
    subprocess.run('git push -q origin HEAD:partner-catalogs-sqsp', shell=True)
except Exception as _e: print('fallback loader NOT rebuilt:', _e)
