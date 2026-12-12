#!/usr/bin/env python3
"""Every VIDEO on an HQ post must also be a file in the repo (Main Dec 11 8:24pm: "HQ db blobs are not storage (the album flip was
nearly lost that way)"). Reads an HQ posts dump (db_list posts, as_file; one JSON object per line) and the live branch's
assets/social/hq-blobs/INDEX.json + config/hq-blob-files.json. FAIL per video blob with no repo copy.
Usage: hq_blob_backup.py <posts-dump.txt>   (exit 1 on FAIL)"""
import json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def live(path):
    r = subprocess.run(['git', '-C', R, 'show', 'origin/live:' + path], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None
known = {}
idx = live('assets/social/hq-blobs/INDEX.json')
if idx is None: print('FAIL hq-blobs INDEX.json unreadable on origin/live'); sys.exit(1)
for r in json.loads(idx): known[r['blob_id']] = r['path']
known.update({k: v for k, v in json.load(open(os.path.join(R, 'config/hq-blob-files.json'))).items() if not k.startswith('_')})
fails = []
for line in open(sys.argv[1]):
    i = line.find('{')
    if i < 0: continue
    try: r = json.loads(line[i:])
    except Exception: continue
    d = r.get('data') or {}
    if d.get('status') in ('archived', 'killed'): continue
    for m in d.get('media') or []:
        if m.get('type') != 'video': continue
        b = re.sub(r'^/_blob/', '', m.get('url', ''))
        if b not in known: fails.append(f"{r.get('id')}: video {b} ({m.get('label', '')[:50]}) has no repo copy")
        elif not subprocess.run(['git', '-C', R, 'ls-tree', '--name-only', 'origin/live', known[b]], capture_output=True, text=True).stdout.strip():
            fails.append(f"{r.get('id')}: {known[b]} not on the live branch")
for f in fails: print('FAIL', f)
print('HQ BLOBS: PASS (every HQ video has a repo copy)' if not fails else f'HQ BLOBS: {len(fails)} video(s) only in HQ: copy to assets/social/hq-blobs/<post-id>/ + INDEX.json')
sys.exit(1 if fails else 0)
