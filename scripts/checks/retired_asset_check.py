#!/usr/bin/env python3
"""Retired assets stay quarantined (Tiffany Dec 15 12:58pm: "Why does old stuff like that surface? It shouldn't.").
FAIL when:
  Q1  a file OUTSIDE assets/_retired matches a retired pattern: assets/covers/albums/NN-*.jpg (old cover design),
      assets/covers/albums/{w800,v2,options}/..., any *_retired-* folder, assets/social/**/*-retired.* (a Find Your Mat-ch
      capture of a retired mat);
  Q2  a script, builder, config, register, HQ page copy or social folder text file references assets/_retired or a retired
      cover location by a local path (pinned jsDelivr/GitHub URLs on live pages are history and allowed);
      allowed: scripts/covers/uniform_covers.py (rebuilds new covers FROM the old source photos) and the history list
      config/retired-asset-history.txt (one-offs that must not be reused);
  Q3  registers/current-assets.json names a file that does not exist or sits under assets/_retired.
Usage: retired_asset_check.py     Exit 1 on FAIL."""
import os, re, sys, json, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
F, OK = [], []
files = subprocess.run(['git', '-C', ROOT, 'ls-files', '-co', '--exclude-standard', 'assets/covers', 'assets/social', 'scripts', 'builder', 'config', 'registers', 'site/hq'],
                       capture_output=True, text=True).stdout.split('\n')
RET = [re.compile(r'^assets/covers/albums/\d\d-[^/]+\.(jpg|jpeg|png)$'), re.compile(r'^assets/covers/albums/(w800|v2|options)/'),
       re.compile(r'/_retired-[^/]+/'), re.compile(r'^assets/social/.*-retired\.[a-z]+$')]
bad = [f for f in files if f and not f.startswith('assets/_retired/') and any(r.search(f) for r in RET)]
for f in bad[:20]: F.append(f'Q1 retired-pattern file outside assets/_retired: {f} (git mv it under assets/_retired/)')
if len(bad) > 20: F.append(f'Q1 ... and {len(bad) - 20} more')
OK.append(f'Q1 {sum(1 for f in files if f.startswith("assets/covers") or f.startswith("assets/social"))} cover/social files checked')
hist = [l.strip() for l in open(os.path.join(ROOT, 'config/retired-asset-history.txt')) if l.strip() and not l.startswith('#')]
ALLOW = ['scripts/covers/uniform_covers.py', 'scripts/checks/social_preflight.py', 'scripts/checks/retired_asset_check.py', 'scripts/registers/build_current_assets.py', 'config/retired-asset-history.txt',
         'registers/current-assets.json']   # its work lines name where the old source photos are
RECORDS = ('config/album-records/', 'scripts/albumcard/rescued-from-scratchpad-nov19/')   # decision records of past reviews: they point at what she saw, wherever it now lives
REF = re.compile(r'assets/_retired/|assets/covers/albums/(?:\d\d-[a-z0-9-]+\.jpg|w800/|v2/|options/|reel-tall/_retired)')
PINNED = re.compile(r'(@[0-9a-f]{7,40}/|githubusercontent\.com/[^/]+/[^/]+/[0-9a-f]{7,40}/)$')
n = 0
for f in files:
    if not f or not re.search(r'\.(py|js|json|html|md|txt|sh|css)$', f) or f.startswith('assets/_retired/'): continue
    if f.startswith('assets/') and not f.startswith('assets/social/'): continue
    if f in ALLOW or f.startswith(RECORDS) or any(f == h or (h.endswith('/') and f.startswith(h)) for h in hist): continue
    try: t = open(os.path.join(ROOT, f), errors='replace').read()
    except Exception: continue
    n += 1
    for m in REF.finditer(t):
        if PINNED.search(t[max(0, m.start() - 70):m.start()]): continue
        ln = t.count('\n', 0, m.start()) + 1
        F.append(f'Q2 {f}:{ln} references {m.group(0)}... (read the cover from scripts/lib/current_assets.py instead)'); break
OK.append(f'Q2 {n} text files scanned ({len(hist)} history entries allowed)')
try:
    R = json.load(open(os.path.join(ROOT, 'registers/current-assets.json')))['sets']
    for s, e in R.items():
        for k in ('cover', 'reel_cover_tall'):
            p = e.get(k)
            if p and (p.startswith('assets/_retired') or not os.path.exists(os.path.join(ROOT, p))): F.append(f'Q3 register {s}.{k} = {p}: missing or retired')
    OK.append(f'Q3 register: {len(R)} sets point at live files')
except Exception as ex: F.append(f'Q3 registers/current-assets.json unreadable: {ex}')
print('RETIRED ASSETS QUARANTINED: ' + ('FAIL' if F else 'PASS'))
for x in F: print('  FAIL ' + x)
for x in OK: print('  ok   ' + x)
sys.exit(1 if F else 0)
