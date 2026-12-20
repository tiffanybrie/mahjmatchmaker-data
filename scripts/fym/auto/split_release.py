#!/usr/bin/env python3
"""FYM split release (docs/fym/SPLIT-PLAN-dec18.md): a release that changes only HOW the app loads, not what it shows.
Builds $WORK/out/<next folder>/ from the live pinned index, the way build.py would, then the normal gate (gate.sh), QA (qa.py) and
publish.py take it from there.

usage: python3 scripts/fym/auto/split_release.py step1      (rankings by tile set: builder/fym_rksplit.py)
       python3 scripts/fym/auto/split_release.py step2      (catalog by brand + search index: builder/fym_dsplit.py)
       python3 scripts/fym/auto/split_release.py step4      (same app, its files in the small home: publish with FYM_HOME=fym-app)
       python3 scripts/fym/auto/split_release.py coll1      (My collection slice 1: builder/fym_collection/patch.py slice1; a code release, same catalog)
       python3 scripts/fym/auto/split_release.py coll1b     (My collection slice 1 part 2: spec sections 1, 2, 3, 5; replaces the COLL1 block)
       python3 scripts/fym/auto/split_release.py ack        (after READING docs/fym/MY-COLLECTION-SPEC.md and the newest docs/FOR-REBUILD.md sections)
       python3 scripts/fym/auto/split_release.py coll2      (My collection slice 2, add your own: patch.py slice2, which re-applies slice1 only if live lacks it)
"""
import os, sys, json, re, shutil, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

step = sys.argv[1]; assert step in ('step1', 'step2', 'step4', 'coll1', 'coll1b', 'coll2', 'ux1', 'r35', 'lock', 'ack'), 'unknown step'
# A collection build stops when Main's design or a newer FOR-REBUILD section arrived since the builder last read them
# (Dec 19: the 5:40pm spec was missed and 1.25.31 shipped without its slice-1 parts). config/fym-collection-ack.json
import hashlib
def _cur():
    sp = open(REPO + 'docs/fym/MY-COLLECTION-SPEC.md', 'rb').read()
    hd = [l.strip() for l in open(REPO + 'docs/FOR-REBUILD.md', encoding='utf-8') if l.startswith('## ') or l.startswith('### ')]
    return {'spec_sha': hashlib.sha256(sp).hexdigest(), 'headings': len(hd), 'last': hd[-1] if hd else ''}
ACKF = REPO + 'config/fym-collection-ack.json'
if step == 'ack':
    c = _cur(); c['at'] = datetime.datetime.now().isoformat(timespec='seconds'); json.dump(c, open(ACKF, 'w'), indent=1); print('ACK', c); sys.exit(0)
if step.startswith('coll'):
    c = _cur()
    try: a = json.load(open(ACKF))
    except Exception: a = {}
    if a.get('spec_sha') != c['spec_sha'] or a.get('headings') != c['headings']:
        hd = [l.rstrip() for l in open(REPO + 'docs/FOR-REBUILD.md', encoding='utf-8') if l.startswith('## ') or l.startswith('### ')]
        print('COLLECTION BUILD STOPPED: docs/fym/MY-COLLECTION-SPEC.md or docs/FOR-REBUILD.md changed since the last ack. Read them, then: split_release.py ack')
        print('\n'.join(hd[(a.get('headings') or len(hd) - 3):])); sys.exit(2)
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
if step in ('coll1', 'coll1b'):
    from fym_collection.patch import slice1; h = slice1(h)
if step == 'coll2':
    from fym_collection.patch import slice2; h = slice2(h)
OASIS = None
TW = None
if step == 'r35':
    # 1.25.35: tile widths (42 sets whose own brand's racks are short had none, so their own racks sank: gate [60]) + the Oasis album
    # (Main Dec 19 9:55pm, held out of 1.25.34) + collection code updates (own piece turns My collection On; app mode; delete account).
    from fym_collection.patch import slice2; h = slice2(h)
    sys.path.insert(0, REPO + 'builder/fym_fix_dec20'); import tile_widths, oasis_album
    h, _twc, _twm = tile_widths.apply(h); TW = {'set': len(_twc), 'missing': _twm}; print('TILE WIDTHS', json.dumps(TW))
    if _twm: print('TILE WIDTHS MISSING (own brand sells short racks):', _twm); sys.exit(6)
    h, OASIS, _om = oasis_album.apply(h); oasis_album.lock(_om, OASIS.get('tile_lock')); print('OASIS', json.dumps(OASIS, ensure_ascii=False))
    from fym_ux.patch import ux1; h = ux1(h)   # keeps the UX1 block last, as in 1.25.34
if step == 'lock':
    # RACK LOCK (Tiffany Dec 20 11:07am + 11:15am via Main, FOR-REBUILD 11:10am/11:16am): fym_ux/patch.py LOCK + ux1.js lock line
    from fym_ux.patch import ux1; h = ux1(h)
if step == 'ux1':
    # Main Dec 19 9:55pm (Oasis album live -> FYM) + 10:45pm (UX list items 1 and 3)
    # Dec 20: FYM_NO_OASIS=1 builds UX 1+3 alone (1.25.34: the Oasis wiring grew gate [60] by 30 picks-off rack-order lines; it waits
    # until that passes on its own, it does not ride on an exception)
    if os.environ.get('FYM_NO_OASIS') != '1':
        sys.path.insert(0, REPO + 'builder/fym_fix_dec20'); import oasis_album
        h, OASIS, _om = oasis_album.apply(h); oasis_album.lock(_om, OASIS.get('tile_lock')); print('OASIS', json.dumps(OASIS, ensure_ascii=False))
    from fym_ux.patch import ux1; h = ux1(h)
open(OUT + '/index.html', 'w', encoding='utf-8').write(h)
sys.path.insert(0, REPO + 'builder'); import fym_rksplit
fym_rksplit.split(OUT)
assert fym_rksplit.check(OUT)
if step in ('step2', 'step4', 'coll1', 'coll1b', 'coll2', 'ux1', 'r35', 'lock'):
    fym_dsplit.split(OUT); assert fym_dsplit.check(OUT)
st = state(); st.update(live=LIVEV, live_index=LJ['index'], built=NEWV, folder=FOLD, tag=TAG, pin=PIN, raw=RAW,
                        built_at=now().isoformat(timespec='seconds'))
save_state(st)
LBL = {'step1': 'split step 1: rankings by tile set', 'step2': 'split step 2: catalog by brand + search index', 'step4': 'split step 4: its own small home', 'coll1': 'My collection, slice 1: I own this', 'coll1b': 'My collection, slice 1 part 2: three positions, Got it!, New for my tiles', 'coll2': 'My collection, slice 2: add your own', 'ux1': 'Racks named on the table, one name per action' + ('' if os.environ.get('FYM_NO_OASIS') == '1' else ', Oasis album'), 'r35': 'Oasis album, every brand\u2019s own racks back near the top', 'lock': 'Rack lock: the rack you pick stays on every mat'}[step]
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
if step == 'coll1':
    SUM1.update(kind='feature', label='My collection, slice 1: I own this', notes=[
        '"+ Mine" on every tile set, mat and rack (deck cards, grids, search results, My hearts, the match card): one tap puts it in My collection. Hearts stay separate (a heart = I like it; Mine = I have it).',
        'My collection shelf (Tiles / Mats / Racks) from the top bar, the My hearts sheet and the brand bar; saved on the device and to the account like hearts.',
        'Add something you own: searches the whole catalog by name or brand first.',
        'Every picker (tiles, mat door, mat deck, racks, Table view) shows "From my collection" beside the catalog, and a "My collection only" switch shows nothing but what you own.',
        'On the match card a piece you own says "In my collection" instead of Shop, and the text/email list notes it.'],
        row='MY COLLECTION SLICE 1 (FOR-REBUILD Dec 19 5:26pm/5:32pm): builder/fym_collection/patch.py slice1 (coll1.js/css): OWN store fym_own_v1 + account user_metadata.fym.own, + Mine pill (STB), shelf, search-first add, OWNSTRIP in INSB/TINS/tile filters, My collection only via INSF/INSG/TGF/TGON/OWNTV, match card In my collection. Same catalog.')
if step == 'coll1b':
    SUM1.update(kind='feature', label=LBL, notes=[
        'One "My collection" control in the header with three positions: Off (the app as before), On (your pieces first in every list, then the catalog; turns on by itself with your first piece) and Only mine (nothing but what you own: no prices, no code lines, "Make my match card"). The same control sits in every picker.',
        '"Got it!" on My hearts moves a piece you wanted into My collection (with Undo).',
        '"What\'s on your table?": pick a brand and tap everything you own, retired pieces included.',
        '"New for my tiles": mats added since Dec 2, best match for your tiles first (from the shelf or the mat step). "Shop my collection": your own mats and racks ranked for your tiles.',
        'Taking something out can be undone; signed out, the app offers to save your collection after 3 pieces; pieces you own carry no discount-code line on the match card.'],
        row='MY COLLECTION SLICE 1 PART 2 (docs/fym/MY-COLLECTION-SPEC.md 1, 2, 3, 5): coll1.js S.cmode off/on/only (fym_coll_mode + account fym.cmode), header menu #cmenu, pinning in INSF/INSG/TGF/OWNTV, Only mine hides PRC/bnote/.prw and adds every owned piece to decks, Got it! (window capture), utoast undo, brand helper, COLLNEW (builder/fym_collection/newmats.py; build.py adds daily adds), codeLine skips owned pieces. patch.py replaces the COLL1 block.')
if step == 'coll2':
    SUM1.update(kind='feature', label='My collection, slice 2: add your own', notes=[
        '"Not in our catalog? Add your own" in My collection: take or choose a photo of your tiles, mat or racks, drag a box to crop, name it, and the app reads its colours the way it reads the catalog\'s.',
        'Your photo stays on your device (it is shrunk before saving, never uploaded): only you see it. Nothing public, nothing to review.',
        'Your own piece works everywhere a catalog piece does: Table view, Up close, Aerial, the match card, and matching (your mat ranks tile sets by colour; your tiles rank mats).',
        'On the match card your own piece says "In my collection", never Shop.'],
        row='MY COLLECTION SLICE 2 (FOR-REBUILD Dec 19 5:26pm/5:32pm): builder/fym_collection/coll2.js/css via patch.py slice2: IndexedDB fym_mine (photos on device only), crop + client downscale (1200/320 px, 30 MB cap), palette with the catalog colour code (tilerank_v118 family/score_set port), items injected as u:<id> mats/racks and u-<id> tile sets so every view, the card and matching use them. Account photo sync not in this slice.')
if step.startswith('coll') or step in ('ux1', 'r35', 'lock'):
    # Dec 20 (audit: twice the gate's node checks crashed on browser-only code in the collection block): run the gate's node
    # page check on this build now, so a load-time crash stops here instead of at the gate.
    import tempfile, subprocess, shutil, fym_fastload
    _F = os.environ.get('FYM_FSP', '/tmp/fymfsp'); _NF = FOLD; _G = tempfile.mkdtemp(prefix='collgate_'); _R = tempfile.mkdtemp(prefix='collnode_')
    try:
        shutil.rmtree(_F + '/site-app/' + _NF, ignore_errors=True); shutil.copytree(OUT, _F + '/site-app/' + _NF)
        shutil.rmtree(_G); subprocess.run(['python3', REPO + 'builder/fym_fix_nov30c/gate_dir.py', _F, _NF, _G], check=True, capture_output=True)
        for _f in os.listdir(_G):
            if _f not in ('index.html', 'c'): os.symlink(os.path.realpath(os.path.join(_G, _f)), os.path.join(_R, _f))
        fym_fastload.rehydrate(_G, _R)
        _r = subprocess.run(['node', REPO + 'builder/fym_matdoor_check.js', _R], capture_output=True, text=True, timeout=300)
        _bad = [x for x in (json.loads(_r.stdout.strip().splitlines()[-1]).get('fails', []) if _r.stdout.strip() else ['no output: ' + _r.stderr[-300:]])
                if 'failed to run in node' in x or 'could not run' in x or 'no output' in x]
    finally:
        for _d in (_R, _G, _F + '/site-app/' + _NF): shutil.rmtree(_d, ignore_errors=True)
    if _bad: print('COLL NODE CHECK FAIL (the gate would fail [22]/[60]/[166b]):', _bad[:3]); sys.exit(4)
    print('COLL NODE CHECK PASS (page runs in the gate\'s node stub)')
    # Dec 20 (1.25.32 QA: "Make it official" froze the page; the gate and qa_slowstart never make a card): really make a match card
    _mc = subprocess.run(['python3', REPO + 'scripts/fym/auto/qa_makecard.py', OUT, os.environ.get('FYM_FSP', '/tmp/fymfsp')], capture_output=True, text=True, timeout=900)
    _ml = [x for x in _mc.stdout.splitlines() if x.startswith('MAKECARD')]
    print(_ml[-1][:600] if _ml else 'MAKECARD no output: ' + _mc.stderr[-300:])
    if _mc.returncode != 0: sys.exit(5)
    # Dec 20 rack lock (Tiffany 11:07am): every build that carries it really locks, swipes, unlocks and uses Use my racks
    if 'R2LOCKINFO' in open(OUT + '/index.html', encoding='utf-8').read():
        _rl = subprocess.run(['python3', REPO + 'scripts/fym/auto/qa_racklock.py', OUT, os.environ.get('FYM_FSP', '/tmp/fymfsp')], capture_output=True, text=True, timeout=900)
        _rll = [x for x in _rl.stdout.splitlines() if x.startswith('RACKLOCK')]
        print(_rll[-1][:600] if _rll else 'RACKLOCK no output: ' + _rl.stderr[-300:])
        if _rl.returncode != 0: sys.exit(7)
if step == 'ux1':
    SUM1.update(kind='feature', label=LBL, notes=[
        'Table view names the racks it draws, brand and all, right under the mat: "Racks shown: Oh My Mahjong Pink Quartz · Change". The Racks step says the brand too.',
        'One name per action: the card button is "Make my match card" everywhere (it was also "Make it official" and "Shop + make my match card"); racks are "Choose your racks" / "Change your racks"; the card screen says "It\u2019s a mat-ch!".',
        f'Oasis: Tiffany\u2019s matches now follow her live Oasis album ({(OASIS or {}).get("added", 0)} mats, her order, with Pink Quartz + Lagoon Wood racks), and the set links to the album.'][:3 if OASIS else 2],
        row='UX LIST ITEMS 1 + 3 (docs/fym/AUDIT-AND-LAUNCH-PITCH-2026-12-19.md, Main Dec 19 10:45pm) via builder/fym_ux/patch.py ux1 (text patches + UX1 block: .rksh line from R2CTX(card).rack, RACKFULL brand + rackLabel)' + ('; OASIS ALBUM (Main 9:55pm) via builder/fym_fix_dec20/oasis_album.py (manifest order, hidden listings -> their design card, locks.json sets.oasis.m + tiles album photo).' if OASIS else '.'))
if step == 'r35':
    SUM1.update(kind='feature', label=LBL, notes=[
        f'Oasis: Tiffany\u2019s matches now follow her live Oasis album ({(OASIS or {}).get("added", 0)} mats, her order, with Pink Quartz + Lagoon Wood racks), and the set links to the album.',
        f'Every tile set now knows its tile size ({(TW or {}).get("set", 0)} sets added from each maker\u2019s product page): Oh My Mahjong, Sweet Jojo, Bam! Let\u2019s Mahjong, Virora and Yellow Mountain sets no longer push their own racks to the back as \u201ctoo short\u201d.',
        'Adding your own photo to My collection now turns My collection On the first time, the same as tapping + Mine.'],
        row='OASIS ALBUM (Main Dec 19 9:55pm, held out of 1.25.34) via builder/fym_fix_dec20/oasis_album.py (manifest order, hidden listings -> their design card, locks sets.oasis.m + tiles album photo); TILE WIDTHS via builder/fym_fix_dec20/tile_widths.py from config/fym-rack-fit-nov01.json (42 rows from product pages Dec 20; gate [180]); COLL2 re-applied (own piece -> On; app mode; delete account rpc).')
if step == 'lock':
    SUM1.update(kind='feature', label=LBL, notes=[
        'Pick a rack with Change and it stays on every next mat in the swipe: the line under the mat reads "Rack locked" with an Unlock tap. Unlock and each mat gets its own best rack again (Tiffany Dec 20).',
        'Use my racks opens every rack in your My collection, with photos; tap one to lock it. It never picks among your racks for you.',
        'A locked rack that is too short for the tile set stays on the table and the card says "Too short for this tile set". Changing tile sets clears the lock.'],
        row='RACK LOCK (Tiffany Dec 20 11:07am + 11:15am via Main FOR-REBUILD): builder/fym_ux/patch.py LOCK (pickRack returns S.rlock for its tile set; swapRack sets it; R2LOCKINFO/R2UNLOCK/R2LOCK) + ux1.js (Rack locked line, Unlock, Use my racks sheet from OWN r: items, too-short note, cleared on tile set change).')
jsave(WORK + '/summary.json', SUM1, indent=1)
print(f'SPLIT BUILT {NEWV} in {OUT} (live {LIVEV}); next: gate.sh, qa.py, independent QA, publish.py')
