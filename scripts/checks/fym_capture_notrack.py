#!/usr/bin/env python3
"""Claude's own screenshots and recordings of Find Your Mat-ch must never count as visits
(Tiffany Dec 31 2026 1:16pm: "are some of the visits going to be you or the social chat ... taking screenshots?";
Dec 30 showed 346 visits, about 315 of them Claude's captures for the album ads and rebuilt reels).
Every Playwright script that loads the app has to block the counter: a route that aborts https://script.google.com/**.
`--fix` adds the line after each new_page(...). Exit 1 if any script still lacks it."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
LINE = "{ind}{var}.route('https://script.google.com/**', lambda r: r.abort())  # never count Claude's captures as Find Your Mat-ch visits\n"
APP = re.compile(r"find-your-match|fym\.local|fym[-_]v?\d|/fym/|find_your_match", re.I)
EXEMPT = {  # not the live app: old local builds from before the counter existed, or static html pages
    'builder/fym_qa_oct19/tfym.py', 'builder/qa/fym_backs_dump.py', 'builder/qa/fym_flow_brandlock.py',
    'scripts/social/highlights/stories.py', 'scripts/social/pinned/fym_split.py', 'scripts/social/pinned/fym_split_live.py'}
bad = []
for p in sorted(list((ROOT / 'scripts').rglob('*.py')) + list((ROOT / 'builder').rglob('*.py'))):
    if p.name == 'fym_capture_notrack.py' or str(p.relative_to(ROOT)) in EXEMPT: continue
    try: t = p.read_text()
    except Exception: continue
    if 'playwright' not in t or not APP.search(t) or 'script.google.com' in t: continue
    if '--fix' in sys.argv:
        out, n = [], 0
        for ln in t.splitlines(keepends=True):
            out.append(ln)
            m = re.match(r"(\s*)(\w+)\s*=\s*(?:await\s+)?[\w.\[\]]+\.new_page\(", ln)
            if m and ln.rstrip().endswith(')'):
                out.append(LINE.format(ind=m.group(1), var=m.group(2))); n += 1
        if n: p.write_text(''.join(out)); print(f'fixed {p.relative_to(ROOT)} ({n})'); continue
    bad.append(str(p.relative_to(ROOT)))
if bad:
    print('FAIL Find Your Mat-ch capture scripts that would count as visits (no script.google.com block):')
    for b in bad: print('  ', b)
    sys.exit(1)
print('PASS every Playwright script that loads Find Your Mat-ch blocks the visit counter')
