#!/usr/bin/env python3
"""Warm every pinned jsDelivr file of an FYM build before live.json flips (Dec 5 2026).
Why: after each push of new build files jsDelivr answers 403 "Package size exceeded the configured limit of 50 MB" for some
of them for a few minutes; a flip during that window shows thumbnails instead of photos (QA caught it on 1.25.9).
Usage: warm_pins.py <build_dir on disk> <sha of the commit that holds its files> [--tries 12]
Fetches every file under the build dir (except index.html and *PIN links) at its pinned URL until all answer 200.
Exit 0 = all 200 (safe to flip); exit 1 = some still failing (do NOT flip)."""
import sys, os, time, urllib.request, urllib.error
B, sha = sys.argv[1].rstrip('/'), sys.argv[2]; tries = int(sys.argv[sys.argv.index('--tries') + 1]) if '--tries' in sys.argv else 12
name = os.path.basename(B); files = []
for r, ds, fs in os.walk(B):
    ds[:] = [d for d in ds if not os.path.islink(os.path.join(r, d))]
    for f in fs:
        p = os.path.relpath(os.path.join(r, f), B)
        if p != 'index.html': files.append(p)
def code(p):
    try: return urllib.request.urlopen(f'https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@{sha}/site-app/{name}/{p}', timeout=40).status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return 0
left = files; last = {}
for t in range(tries):
    last = {p: code(p) for p in left}; left = [p for p in left if last[p] != 200]
    print(f'try {t + 1}: {len(files) - len(left)}/{len(files)} at 200' + (f'; waiting on {left[:4]}' if left else ''), flush=True)
    if not left: break
    time.sleep(90 if left and all(last[p] == 429 for p in left) else 20)   # 429 = jsDelivr rate-limits us: back off, do not hammer (Dec 19)
print('WARM PASS' if not left else 'WARM FAIL: ' + ', '.join(left)); sys.exit(1 if left else 0)
