#!/usr/bin/env python3
"""Google screenshots are the research record (Tiffany Dec 11 12:03am; docs/google/SIGNED-OUT-CHECKS.md last section).
Reads the live branch (origin/live). FAIL lines:
  - a docs/google/tiffany-checks/<date>/README.md names an image that is not in the repo
  - a tiffany-checks/<date>/ folder has images but no README.md (no record of what each shows)
  - checker screenshots (docs/google/screens/<date>/) missing for a day the checker ran, ONCE the Google check task
    saves them (docs/google/screens/RULE-LIVE exists, written when the task prompt change is approved on her Mac).
Run: python3 scripts/rebuild/screenshot_check.py   (exit 1 on FAIL)"""
import subprocess, re, sys, datetime as dt
BR = 'origin/live'
def ls(p):
    r = subprocess.run(['git', 'ls-tree', '-r', '--name-only', BR, p], capture_output=True, text=True)
    return r.stdout.split()
def show(p):
    r = subprocess.run(['git', 'show', f'{BR}:{p}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None
files = ls('docs/google/tiffany-checks/')
fails, days = [], sorted({f.split('/')[3] for f in files if re.match(r'docs/google/tiffany-checks/\d{4}-\d{2}-\d{2}/', f)})
readmes = {f: (show(f) or '') for f in files if f.endswith('README.md')}
alltext = '\n'.join(readmes.values())
for d in days:
    base = f'docs/google/tiffany-checks/{d}/'
    imgs = sorted(f[len(base):] for f in files if f.startswith(base) and re.search(r'\.(jpe?g|png|webp)$', f, re.I))
    # her rule 1: a README line PER IMAGE (AI Overview text + code order, sources, our regular spot, AI Mode). A folder-level line
    # ("1029/ = her 10:27am screenshots") does not say what each image shows.
    undescribed = [i for i in imgs if i not in alltext and i.split('/')[-1] not in readmes.get(base + 'README.md', '')]
    if undescribed: fails.append(f'FAIL screenshots {d}: {len(undescribed)} of {len(imgs)} image(s) have no README line saying what they show, e.g. {undescribed[0]}')
    rd = readmes.get(base + 'README.md')
    if rd:
        named = set(re.findall(r'([\w-]+\.(?:jpe?g|png|webp))', rd, re.I))
        miss = sorted(n for n in named if not any(i.split('/')[-1] == n for i in imgs))
        if miss: fails.append(f'FAIL screenshots {d}: README names {len(miss)} image(s) not in the repo, e.g. {miss[0]}')
live = bool(ls('docs/google/screens/RULE-LIVE'))
today = dt.date.today().isoformat()
chk = 'checker screenshots: ' + ((f"{len(ls(f'docs/google/screens/{today}/'))} today") if live else 'not required yet (Google check task prompt not yet changed; docs/google/screens/RULE-LIVE absent)')
if live and not ls(f'docs/google/screens/{today}/') and dt.datetime.now().hour >= 10:
    fails.append(f'FAIL checker screenshots: none saved for {today} (rule live)')
print('\n'.join(fails) if fails else f'SCREENSHOTS PASS: {len(days)} day(s) of her checks, every README image present; {chk}')
sys.exit(1 if fails else 0)
