#!/usr/bin/env python3
"""FYM split release (docs/fym/SPLIT-PLAN-dec18.md): a release that changes only HOW the app loads, not what it shows.
Builds $WORK/out/<next folder>/ from the live pinned index, the way build.py would, then the normal gate (gate.sh), QA (qa.py) and
publish.py take it from there.

usage: python3 scripts/fym/auto/split_release.py step1      (rankings by tile set: builder/fym_rksplit.py)
       python3 scripts/fym/auto/split_release.py step2      (catalog by brand + search index: builder/fym_dsplit.py)
       python3 scripts/fym/auto/split_release.py step4      (same app, its files in the small home: publish with FYM_HOME=fym-app)
"""
import os, sys, json, re, shutil, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

step = sys.argv[1]; assert step in ('step1', 'step2', 'step4'), 'unknown step'
LJ = getjson(RAW_LIVE); LIVEV = LJ['version']
h = get(LJ['index'], 180)
sys.path.insert(0, REPO + 'builder'); import fym_dsplit; h = fym_dsplit.full_html(h)   # a split live page -> its full form
assert ('Find Your Mat-ch ' + LIVEV) in h
NEWV = bump(LIVEV)
FOLD = folder(NEWV)
NUM = NEWV.replace('.', ''); PIN, RAW, TAG = f'V{NUM}PIN/', f'V{NUM}RAW/', f'split{NUM}'
OUT = WORK + '/out/' + FOLD
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/c')
os.makedirs(WORK + '/build/c', exist_ok=True)
open(WORK + '/build/index.html', 'w', encoding='utf-8').write(h)          # the gate's LIVE side
m = re.search(r'/\*FYMLAZY\*/.*?var W=window,CFG=(\{.*?\});\n', h, re.S); cfg = json.loads(m.group(1))
rk = get(cfg['rkb'][0] + cfg['rk'], 240); json.loads(rk)
open(OUT + '/c/rk.json', 'w').write(rk); open(WORK + '/build/c/rk.json', 'w').write(rk)
cfg['rkb'] = [PIN + 'c/', RAW + 'c/']
h = h[:m.start(1)] + json.dumps(cfg, separators=(',', ':'), ensure_ascii=False) + h[m.end(1):]
h = h.replace('Find Your Mat-ch ' + LIVEV, 'Find Your Mat-ch ' + NEWV)
open(OUT + '/index.html', 'w', encoding='utf-8').write(h)
sys.path.insert(0, REPO + 'builder'); import fym_rksplit
fym_rksplit.split(OUT)
assert fym_rksplit.check(OUT)
if step in ('step2', 'step4'):
    fym_dsplit.split(OUT); assert fym_dsplit.check(OUT)
st = state(); st.update(live=LIVEV, live_index=LJ['index'], built=NEWV, folder=FOLD, tag=TAG, pin=PIN, raw=RAW,
                        built_at=now().isoformat(timespec='seconds'))
save_state(st)
LBL = {'step1': 'split step 1: rankings by tile set', 'step2': 'split step 2: catalog by brand + search index', 'step4': 'split step 4: its own small home'}[step]
SUM1 = {'version': NEWV, 'previous': LIVEV, 'date': now().date().isoformat(), 'kind': 'split', 'label': 'split step 1: rankings by tile set',
       'added': [], 'stock': [], 'held': [], 'rejected': [], 'counts': {},
       'notes': ['Loads faster: picking a tile set now downloads that set\'s mat order only (about 6 KB) instead of every set\'s (1.9 MB); picking a mat downloads one small file (about 20 KB).'],
       'row': 'SPLIT STEP 1 (docs/fym/SPLIT-PLAN-dec18.md): rankings by tile set: c/rk/s<i>.json per set + c/rk/m<b>.json for the mat door; the app no longer fetches rk.json (6.1 MB raw / 1.9 MB gz). Same orders, same decks.'}
if step == 'step2':
    SUM1.update(label=LBL, notes=['Opens faster: the first screen no longer downloads every mat, rack and Table view table (index.html 5.4 MB -> about 1.3 MB; '
                                  'first download about 1.5 MB -> 0.5 MB gzipped). Each brand\'s mats are their own small file, fetched in the background '
                                  'right after the first screen; search reads a small names index. Same mats, same order, same decks.'],
                row='SPLIT STEP 2 (docs/fym/SPLIT-PLAN-dec18.md): catalog by brand + search index: c/d/m-<brand>.json per brand, c/d/mx.json search index, '
                    'racks/order/tso/Table view tables + set match lists + tile shop fields in c/d/; index.html keeps what the start screen reads. Same data, same decks (builder/fym_dsplit.py --check: unsplit is byte-identical).')
if step == 'step4':
    SUM1.update(label=LBL, notes=['Same app as the last release. Its files now come from their own small home (branch fym-app: each release is one small '
                                  'commit holding only its own folder), so jsDelivr serves a ~15 MB package instead of the 8 GB repository.'],
                row='SPLIT STEP 4 (docs/fym/SPLIT-PLAN-dec18.md): its own small home: release files published to branch fym-app, one commit per release holding only its folder (scripts/fym/auto/publish.py commit_home); live.json stays on fym-site-preview. Same app.')
jsave(WORK + '/summary.json', SUM1, indent=1)
print(f'SPLIT BUILT {NEWV} in {OUT} (live {LIVEV}); next: gate.sh, qa.py, independent QA, publish.py')
