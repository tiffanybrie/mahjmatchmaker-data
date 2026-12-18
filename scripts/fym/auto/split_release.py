#!/usr/bin/env python3
"""FYM split release (docs/fym/SPLIT-PLAN-dec18.md): a release that changes only HOW the app loads, not what it shows.
Builds $WORK/out/<next folder>/ from the live pinned index, the way build.py would, then the normal gate (gate.sh), QA (qa.py) and
publish.py take it from there.

usage: python3 scripts/fym/auto/split_release.py step1      (rankings by tile set: builder/fym_rksplit.py)
"""
import os, sys, json, re, shutil, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

step = sys.argv[1]; assert step in ('step1',), 'unknown step'
LJ = getjson(RAW_LIVE); LIVEV = LJ['version']
h = get(LJ['index'], 180)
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
st = state(); st.update(live=LIVEV, live_index=LJ['index'], built=NEWV, folder=FOLD, tag=TAG, pin=PIN, raw=RAW,
                        built_at=now().isoformat(timespec='seconds'))
save_state(st)
SUM = {'version': NEWV, 'previous': LIVEV, 'date': now().date().isoformat(), 'kind': 'split', 'label': 'split step 1: rankings by tile set',
       'added': [], 'stock': [], 'held': [], 'rejected': [], 'counts': {},
       'notes': ['Loads faster: picking a tile set now downloads that set\'s mat order only (about 6 KB) instead of every set\'s (1.9 MB); picking a mat downloads one small file (about 20 KB).'],
       'row': 'SPLIT STEP 1 (docs/fym/SPLIT-PLAN-dec18.md): rankings by tile set: c/rk/s<i>.json per set + c/rk/m<b>.json for the mat door; the app no longer fetches rk.json (6.1 MB raw / 1.9 MB gz). Same orders, same decks.'}
jsave(WORK + '/summary.json', SUM, indent=1)
print(f'SPLIT BUILT {NEWV} in {OUT} (live {LIVEV}); next: gate.sh, qa.py, independent QA, publish.py')
