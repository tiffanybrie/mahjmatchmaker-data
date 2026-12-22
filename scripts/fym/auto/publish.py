#!/usr/bin/env python3
"""FYM auto release, step 4 of 4: PUBLISH (scripts/fym/auto/RUNBOOK.md). Only after gate PASS and the independent QA said SHIP.
On fym-site-preview, through a private git index (no checkout, nothing else on the branch touched):
  A. the release folder's files (c/rk.json, c/a<n>.json, <tag>/ photos + wall patches)            -> push
  B. index.html with V<n>PIN/ and V<n>RAW/ swapped for jsDelivr / raw GitHub @A                     -> push
  C. warm every pinned file on jsDelivr (scripts/fym/warm_pins.py, then the index) until all answer 200
  D. site-app/live.json -> the new index, previous kept                                              -> push
  E. verify: live.json on raw GitHub names the new version and its index answers with that version
Then writes the page log (page/log-<n>.json + page/entry.js for the What Went Into the App artifact) and the docs/FYM-VERSIONS.md row.
Usage: python3 scripts/fym/auto/publish.py <git dir with origin = tiffanybrie/mahjmatchmaker-data> [--dry-run]
Exit 1 = stopped before D (live untouched) or E failed (prints which)."""
import os, sys, json, re, time, subprocess, datetime, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

G = os.path.abspath(sys.argv[1]); DRY = '--dry-run' in sys.argv
st = state(); SUM = jload(WORK + '/summary.json'); NEWV = SUM['version']; FOLD = st['folder']; OUT = WORK + '/out/' + FOLD
PIN, RAWP = st['pin'], st['raw']; assert st.get('built') == NEWV
TRAILER = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: ' + os.environ.get('CLAUDE_SESSION_URL', 'https://claude.ai/code (scheduled FYM auto release)') + '\n'
env = dict(os.environ, GIT_INDEX_FILE=WORK + '/git-index')


def git(*a, inp=None, ok=False, e=None):
    r = subprocess.run(['git', '-C', G] + list(a), capture_output=True, text=True, input=inp, env=e or os.environ)
    if r.returncode and not ok: sys.exit(f'PUBLISH STOPPED: git {" ".join(a[:3])}: {r.stderr[-600:]}')
    return r.stdout.strip()


def tip(branch='fym-site-preview'):
    r = subprocess.run(['git', '-C', G, 'fetch', '-q', '--depth', '2', '--filter=blob:none', 'origin', branch], capture_output=True, text=True)
    if r.returncode:
        if branch != 'fym-site-preview' and "couldn't find remote ref" in r.stderr: return None   # the small home's first release
        sys.exit(f'PUBLISH STOPPED: git fetch {branch}: {r.stderr[-400:]}')
    return git('rev-parse', 'FETCH_HEAD')


# FYM split step 4 (Dec 19, docs/fym/SPLIT-PLAN-dec18.md "its own small home"): release files go to branch HOME, one commit per release whose
# tree holds ONLY that release folder (no history of other files in it), so the jsDelivr package for a pinned URL is one release (~15 MB),
# not the 8 GB tree. live.json stays on fym-site-preview (the page block reads it there). config/fym-home.json names the branch;
# without it (or with FYM_HOME=fym-site-preview) releases go to fym-site-preview as before.
HOME = os.environ.get('FYM_HOME') or (jload(REPO + 'config/fym-home.json', {}) or {}).get('branch') or 'fym-site-preview'


def commit_home(files, msg, on=None):
    """one commit on HOME: tree = `on`'s tree (or empty) + files; parent = HOME's tip (history only)"""
    if HOME == 'fym-site-preview': return commit(files, msg)
    for attempt in range(4):
        parent = tip(HOME)
        if parent:   # guard: a release-only tree on a content branch would delete everything else on it
            bad = [x for x in git('ls-tree', '-r', '--name-only', parent).split('\n') if x and not re.match(r'site-app/fym-v[^/]+/', x)]
            if bad: sys.exit(f'PUBLISH STOPPED: home branch {HOME} holds files outside site-app/fym-v*/ (e.g. {bad[0]}): not a release-only branch')
        if os.path.exists(env['GIT_INDEX_FILE']): os.remove(env['GIT_INDEX_FILE'])
        if on: git('read-tree', on, e=env)
        else: git('read-tree', '--empty', e=env)
        for rp, lp in files.items():
            bl = git('hash-object', '-w', lp); git('update-index', '--add', '--cacheinfo', f'100644,{bl},{rp}', e=env)
        tr = git('write-tree', e=env)
        c = git('commit-tree', tr, *(['-p', parent] if parent else []), inp=msg + TRAILER)
        if DRY: print('DRY commit', HOME, c, len(files), 'files:', msg.splitlines()[0]); return c
        r = subprocess.run(['git', '-C', G, 'push', '-q', 'origin', f'{c}:refs/heads/{HOME}'], capture_output=True, text=True)
        if not r.returncode: return c
        time.sleep(5 * (attempt + 1))
    sys.exit(f'PUBLISH STOPPED: push to {HOME} refused 4 times: ' + r.stderr[-400:])


def commit(files, msg):
    """files: {path in repo: local file}; one commit on top of the current fym-site-preview tip, pushed; retried on a race"""
    for attempt in range(4):
        base = tip()
        if os.path.exists(env['GIT_INDEX_FILE']): os.remove(env['GIT_INDEX_FILE'])
        git('read-tree', base, e=env)
        for rp, lp in files.items():
            bl = git('hash-object', '-w', lp); git('update-index', '--add', '--cacheinfo', f'100644,{bl},{rp}', e=env)
        tr = git('write-tree', e=env)
        c = git('commit-tree', tr, '-p', base, inp=msg + TRAILER)
        if DRY: print('DRY commit', c, len(files), 'files:', msg.splitlines()[0]); return c
        r = subprocess.run(['git', '-C', G, 'push', '-q', 'origin', f'{c}:refs/heads/fym-site-preview'], capture_output=True, text=True)
        if not r.returncode: return c
        time.sleep(5 * (attempt + 1))
    sys.exit('PUBLISH STOPPED: push to fym-site-preview refused 4 times: ' + r.stderr[-400:])


LJ = getjson(RAW_LIVE)
if LJ['version'] != SUM['previous']: sys.exit(f"PUBLISH STOPPED: live moved to {LJ['version']} while this was built on {SUM['previous']}: rebuild")
# A
files = {}
for root, _, fs in os.walk(OUT):
    for f in fs:
        lp = os.path.join(root, f); rel = os.path.relpath(lp, OUT)
        if rel != 'index.html': files[f'site-app/{FOLD}/{rel}'] = lp
big = [f'{p} ({os.path.getsize(l) / 1e6:.1f} MB)' for p, l in files.items() if os.path.getsize(l) > 15_000_000]
if os.path.getsize(OUT + '/index.html') > 15_000_000: big.append('index.html')
if big: sys.exit('PUBLISH STOPPED: jsDelivr will not serve files this big (its per-file limit is 20 MB): ' + ', '.join(big))
# Dec 21 (1.25.38 shipped two Miss Mahjong tile photos as "V12538PIN/..." links): since the data split, tile/wall data lives in
# c/d/*.json, which this step used to publish as built, placeholders and all; only index.html was swapped. Now: commit the assets
# without those data files (A1), swap the placeholders in them for @A1 links, and commit them on top (A2 = A). Nothing may be
# published with a placeholder left in ANY text file.
_ph = re.compile(r'V\d+(PIN|RAW)/')
_dfix = {rp: lp for rp, lp in files.items() if lp.endswith('.json') and _ph.search(open(lp, encoding='utf-8', errors='ignore').read())}
A = os.environ.get('FYM_RESUME_A')
if not A:
    _base = {rp: lp for rp, lp in files.items() if rp not in _dfix}
    A = commit_home(_base, f'FYM {NEWV} assets: {FOLD} (auto release: {SUM["counts"]}, stock {SUM.get("stock_counts")})')
    if _dfix:
        os.makedirs(WORK + '/dfix', exist_ok=True); _fx = {}
        for rp, lp in _dfix.items():
            t = open(lp, encoding='utf-8').read().replace(PIN, f'{JSD}{A}/site-app/{FOLD}/').replace(RAWP, f'{RAWB}{A}/site-app/{FOLD}/')
            if _ph.search(t): sys.exit(f'PUBLISH STOPPED (live untouched): {rp} still has a placeholder from another release: ' + _ph.search(t).group(0))
            q = WORK + '/dfix/' + rp.replace('/', '__'); open(q, 'w', encoding='utf-8').write(t); _fx[rp] = q
        A = commit_home(_fx, on=A, msg=f'FYM {NEWV} data files: placeholders pinned to assets @{A[:8]} ({len(_fx)} files)')
        print('A2 data files pinned', A, len(_fx))
print('A assets', A, len(files), 'files on', HOME)
# Dec 21: the photo records name this release's photos by placeholder too (build.py TF[...]['photo']); pin them to @A so the next
# build's gate [3c] compares like with like (1.25.39 gate: the two 1.25.38 Miss Mahjong tile sets)
_tpf = REPO + 'builder/fym_flags/tile_photo_flags.json'
if not DRY and os.path.exists(_tpf):
    _t = open(_tpf, encoding='utf-8').read()
    if PIN in _t: open(_tpf, 'w', encoding='utf-8').write(_t.replace(PIN, f'{JSD}{A}/site-app/{FOLD}/')); print('A photo records pinned:', _t.count(PIN))
# B
h = open(OUT + '/index.html', encoding='utf-8').read()
assert h.count(PIN) > 0 and (h.count(RAWP) > 0 or SUM.get('kind') == 'backs'), 'pin placeholders missing'   # a walls-only build adds no photo chunks, so it has no RAW placeholder
h = h.replace(PIN, f'{JSD}{A}/site-app/{FOLD}/').replace(RAWP, f'{RAWB}{A}/site-app/{FOLD}/')
assert not re.search(r'V\d+(PIN|RAW)/', h), 'placeholder left in the page'
open(WORK + '/index.pinned.html', 'w', encoding='utf-8').write(h)
Bc = os.environ.get('FYM_RESUME_B') or commit_home({f'site-app/{FOLD}/index.html': WORK + '/index.pinned.html'}, on=A, msg=f'FYM {NEWV} staged: {FOLD}/index.html pinned to assets @{A[:8]} (auto release; gate PASS, independent QA SHIP)')
IDXURL = f'{JSD}{Bc}/site-app/{FOLD}/index.html'
print('B index', Bc)
if DRY: print('DRY: stop before warm + flip'); sys.exit(0)
# C
r = subprocess.run([sys.executable, REPO + 'scripts/fym/warm_pins.py', OUT, A, '--tries', '20'], capture_output=True, text=True)
print('C warm assets:', (r.stdout.strip().splitlines() or [''])[-1][:200])
if r.returncode: sys.exit('PUBLISH STOPPED before the flip (live untouched): jsDelivr did not serve every new file: ' + r.stdout[-500:])
for t in range(30):
    try:
        x = get(IDXURL, 120)
        if ('Find Your Mat-ch ' + NEWV) in x: break
    except Exception as e: x = str(e)
    time.sleep(20)
else: sys.exit('PUBLISH STOPPED before the flip (live untouched): jsDelivr never served the new index: ' + x[:200])
# D
n = dict(LJ); n['previous'] = {k: LJ[k] for k in ('version', 'index', 'base', 'shipped')}
n['version'] = NEWV; n['index'] = IDXURL; n['shipped'] = now().isoformat(timespec='seconds')
jsave(WORK + '/live.json', n, indent=2)
Cc = commit({'site-app/live.json': WORK + '/live.json'}, f'FYM {NEWV} LIVE: live.json -> {FOLD} index @{Bc[:8]} (auto release: {SUM["counts"]}; gate PASS; independent QA SHIP)')
print('D live.json', Cc)
# E
ok = False
for t in range(20):
    try:
        lj = json.loads(get(f'{RAWB}{Cc}/site-app/live.json')); ok = lj['version'] == NEWV and ('Find Your Mat-ch ' + NEWV) in get(lj['index'], 120)
    except Exception: ok = False
    if ok: break
    time.sleep(15)
st.update(home=HOME, shipped=NEWV, shipped_at=n['shipped'], index=IDXURL, commits={'assets': A, 'index': Bc, 'live': Cc}, verified=ok,
          next_since=(now().date() - datetime.timedelta(days=3)).isoformat()); save_state(st)
# page log + versions row (the run publishes page/* to the artifact and commits the repo records)
os.makedirs(WORK + '/page', exist_ok=True); NUM = NEWV.replace('.', '')
rows = [dict(rel=NEWV, date=SUM['date'], kind=a['kind'], brand=a['brand'], name=a['name'], change=a['change'], img=a.get('img', ''), code=True) for a in SUM['added']]
rows += [dict(rel=NEWV, date=SUM['date'], kind={'m': 'Mat', 't': 'Tile set', 'r': 'Rack'}[s['key'][0]], brand=s.get('brand') or '', name=s.get('name') or '', change=s['change'], img='', code=True) for s in SUM['stock']]
jsave(WORK + f'/page/log-{NUM}.json', rows, indent=None)
cnt = [[str(v), {'Mat': 'mats added', 'Tile set': 'tile sets added', 'Rack': 'racks added'}[k]] for k, v in SUM['counts'].items()]
cnt += [[str(v), k.lower()] for k, v in (SUM.get('stock_counts') or {}).items()] + [['0', 'removed']]
held = [f"{x['brand']} {x['name']}: {x['why']}" for x in SUM['held']] + [f"{x['brand']} {x['name']}: {x['why']}" for x in SUM['rejected']]
d_ = datetime.datetime.fromisoformat(n['shipped'])
when = 'Live ' + d_.strftime('%a %b ') + str(d_.day) + ', ' + d_.strftime('%I:%M %p').lstrip('0')
what = [f"Same look. Table view walls: {SUM['label']}. Each set below now draws its walls from a real photo of its own tile backs (the store's or the album page's photo), checked by eye, gate [177] and an independent QA."] + [f"{b['name']}" for b in SUM['backs']] if SUM.get('kind') == 'backs' else ['Same look. Added by the scheduled FYM release (store read, photo check, gate, independent QA) with no hand steps.',
        f"Stock re-read from every partner shop: the app now says \"Stock checked {SUM.get('stock_checked', '')}\"." if SUM.get('stock_checked') else 'Stock was not re-read this time.']
if SUM.get('kind') == 'backs': cnt = [[str(len(SUM['backs'])), 'tile sets with real walls'], [str(len(SUM.get('backs_exceptions', []))), 'no back photo (plain kept)']]
if SUM.get('kind') == 'split': what = [f"Same look, same app. {SUM.get('label', '')}."]
if SUM.get('kind') == 'feature': what = [f"{SUM.get('label', '')}. Same catalog."]   # not an auto release: no 'scheduled release' / stock lines (Dec 19)
what += [f"{k}: " + ', '.join(f"{a['name']} ({a['brand']})" for a in SUM['added'] if a['kind'] == k) for k in ('Mat', 'Tile set', 'Rack') if any(a['kind'] == k for a in SUM['added'])]
what += SUM['notes'][:10]
entry = {'v': NEWV, 'when': when, 'counts': cnt, 'notes': [['What changed', what]] + ([['Held, and why', held[:40]]] if held else []), 'data': f'log-{NUM}.json'}
open(WORK + '/page/entry.js', 'w').write(' ' + json.dumps(entry, ensure_ascii=False) + ',\n')
row = f"| {NEWV} | {n['shipped'][:16].replace('T', ' ')} ET LIVE (live.json @{Cc[:8]} -> {FOLD} index @{Bc[:8]}; assets @{A[:8]}) | {HOME} | {SUM['row'] if SUM.get('row') else f"AUTO RELEASE (scripts/fym/auto): added {SUM['counts']}; stock {SUM.get('stock_counts')}; held {len(SUM['held'])}, photo-check rejects {len(SUM['rejected'])}."} Gate PASS, independent QA SHIP. |\n"
FV = open(REPO + 'docs/FYM-VERSIONS.md', encoding='utf-8').read().split('\n')
last = max(k for k, l in enumerate(FV) if re.match(r'\| 1\.\d+', l)); FV.insert(last + 1, row.rstrip('\n'))
open(REPO + 'docs/FYM-VERSIONS.md', 'w', encoding='utf-8').write('\n'.join(FV))
print(f"PUBLISHED {NEWV}: live.json @{Cc[:8]}, verified={ok}; page files in {WORK}/page")
sys.exit(0 if ok else 1)
