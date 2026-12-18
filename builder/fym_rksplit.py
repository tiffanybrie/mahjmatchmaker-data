#!/usr/bin/env python3
"""FYM split, step 1 (docs/fym/SPLIT-PLAN-dec18.md): rankings by tile set.

Before: every visitor's phone fetched c/rk.json (6.1 MB raw, ~1.9 MB gzipped: every set's full mat order) right after the first
screen, and read it whole the first time a set or a mat was picked.
After: the app fetches only what the pick needs:
  c/rk/s<i>.json  one tile set: [rank, cr]  (its full mat order, so decks are exactly what they were; ~13 KB raw, ~5 KB gzipped)
  c/rk/m<b>.json  the mat door: for BS mats at a time (order index ix in block b = ix // BS), each set's position of that mat
                  ([[pos in set 0, pos in set 1, ...] per mat], -1 = not ranked), which is what setsForMat0 read via s.rank.indexOf(ix)
c/rk.json is still written (the gate, rehydrate, prep and build.py read it); the app no longer fetches it.

Shopper-facing: nothing changes. Same orders, same decks; only what is downloaded and when.

usage: fym_rksplit.py <release dir holding index.html + c/rk.json>       (idempotent; run after build, before the gate)
       fym_rksplit.py --check <release dir>                              (proves every per-set and per-mat file equals rk.json)
"""
import sys, os, json, re

BS = 25
MARK = '/*FYMRK2*/'

RT_OLD_START = ' /* rankings */\n'
RT_OLD_END = ' /* idle prefetch'
RT_NEW = r''' /* rankings */
 /*FYMRK2*/ var RK=null,rkP=null,sync=0,RS={},RM={};
 function rkSyncGet(rel){if(typeof XMLHttpRequest==='undefined')throw new Error('FYM rankings not loaded');
  for(var RB=CFG.rkb||CFG.bases,b=0;b<RB.length;b++){try{var x=new XMLHttpRequest();x.open('GET',RB[b]+rel,false);x.send();if(x.status===200){sync++;return JSON.parse(x.responseText);}}catch(e){}}
  throw new Error('FYM rankings could not be loaded: '+rel);}
 function rkLoad(){if(rkP)return rkP;if(CFG.rks){RK=RK||{};return rkP=Promise.resolve(RK);}return rkP=getJSON(CFG.rk,0,0,CFG.rkb).then(function(o){RK=o;return o;},function(e){rkP=null;throw e;});}
 function rkSync(){if(RK&&!CFG.rks)return RK;if(W.__FYMRK){RK=W.__FYMRK;return RK;}RK=rkSyncGet(CFG.rk);return RK;}
 function rkSet(i){if(W.__FYMRK)return [W.__FYMRK.rank[i],W.__FYMRK.cr[i]];return RS[i]||(RS[i]=rkSyncGet('rk/s'+i+'.json'));}
 function rkSetLoad(i){if(!CFG.rks||RS[i]||W.__FYMRK)return Promise.resolve();return getJSON('rk/s'+i+'.json',0,0,CFG.rkb).then(function(o){RS[i]=RS[i]||o;});}
 function pos(i,ix){if(ix<0)return -1;if(!CFG.rks||W.__FYMRK)return D_.sets[i].rank.indexOf(ix);var b=Math.floor(ix/CFG.rks.bs);var m=RM[b]||(RM[b]=rkSyncGet('rk/m'+b+'.json'));var r=m[ix-b*CFG.rks.bs];return r?r[i]:-1;}
 var D_=null;
 function sets(D){D_=D;D.sets.forEach(function(s,i){['rank','cr'].forEach(function(f,fi){Object.defineProperty(s,f,{configurable:true,enumerable:true,get:function(){return CFG.rks?rkSet(i)[fi]:rkSync()[f][i];},
   set:function(v){Object.defineProperty(s,f,{value:v,writable:true,configurable:true,enumerable:true});}});});});}
'''

# the mat door read every visible set's whole order to find one mat's place in it; now one small block file answers for all sets
POS = '(window.FYMLAZY&&FYMLAZY.pos?FYMLAZY.pos(i,ix):s.rank.indexOf(ix))'   # old-form copies (rehydrate, gate tools) have no lazy runtime
APP = [('Math.max(0,ix<0?1e5:s.rank.indexOf(ix))', 'Math.max(0,ix<0?1e5:' + POS + ')'),
       ('(ix<0?1e9:s.rank.indexOf(ix))', '(ix<0?1e9:' + POS + ')')]
EXPORT_OLD = 'W.FYMLAZY={tok:tok,keyOf:keyOf,real:real,get:get,store:store,idx:idx,sets:sets,rkLoad:rkLoad,'
EXPORT_NEW = 'W.FYMLAZY={tok:tok,keyOf:keyOf,real:real,get:get,store:store,idx:idx,sets:sets,rkLoad:rkLoad,rkSetLoad:rkSetLoad,pos:pos,'


def cfg_span(h):
    m = re.search(r'/\*FYMLAZY\*/.*?var W=window,CFG=(\{.*?\});\n', h, re.S)
    return json.loads(m.group(1)), m.start(1), m.end(1)


def files(rk):
    n = len(rk['rank']); per_set = {f'rk/s{i}.json': [rk['rank'][i], rk['cr'][i]] for i in range(n)}
    nm = max(max(r) for r in rk['rank'] if r) + 1
    posn = [[-1] * n for _ in range(nm)]
    for i, r in enumerate(rk['rank']):
        for p, ix in enumerate(r): posn[ix][i] = p
    per_mat = {f'rk/m{b}.json': posn[b * BS:(b + 1) * BS] for b in range((nm + BS - 1) // BS)}
    return per_set, per_mat


def split(d):
    P = os.path.join(d, 'index.html'); h = open(P, encoding='utf-8').read()
    rk = json.load(open(os.path.join(d, 'c', 'rk.json')))
    per_set, per_mat = files(rk)
    os.makedirs(os.path.join(d, 'c', 'rk'), exist_ok=True)
    for rel, v in {**per_set, **per_mat}.items():
        open(os.path.join(d, 'c', rel), 'w').write(json.dumps(v, separators=(',', ':')))
    if MARK not in h:
        a = h.index(RT_OLD_START); b = h.index(RT_OLD_END, a)
        h = h[:a] + RT_NEW + h[b:]
        assert h.count(EXPORT_OLD) == 1, 'FYMLAZY export not found'
        h = h.replace(EXPORT_OLD, EXPORT_NEW)
        for o, n in APP:
            assert h.count(o) == 1, ('mat door line not found once', o, h.count(o))
            h = h.replace(o, n)
    for o, n in APP: assert h.count(n) == 1, ('mat door patch missing', n)
    cfg, i, e = cfg_span(h)
    cfg['rks'] = {'v': 2, 'bs': BS, 'sets': len(per_set), 'mats': len(per_mat)}
    h = h[:i] + json.dumps(cfg, separators=(',', ':'), ensure_ascii=False) + h[e:]
    open(P, 'w', encoding='utf-8').write(h)
    sz = lambda fs: sum(os.path.getsize(os.path.join(d, 'c', r)) for r in fs)
    print(f'rksplit: {len(per_set)} set files ({sz(per_set) / 1e6:.2f} MB, max {max(os.path.getsize(os.path.join(d, "c", r)) for r in per_set) / 1e3:.1f} KB), '
          f'{len(per_mat)} mat-door files ({sz(per_mat) / 1e6:.2f} MB, max {max(os.path.getsize(os.path.join(d, "c", r)) for r in per_mat) / 1e3:.1f} KB); '
          f'rk.json {os.path.getsize(os.path.join(d, "c", "rk.json")) / 1e6:.2f} MB no longer fetched by the app')


def check(d):
    rk = json.load(open(os.path.join(d, 'c', 'rk.json'))); bad = 0
    per_set, per_mat = files(rk)
    for rel, v in {**per_set, **per_mat}.items():
        if json.load(open(os.path.join(d, 'c', rel))) != json.loads(json.dumps(v)): bad += 1; print('DIFFERS', rel)
    # every (set, mat) position equals rk.json's indexOf
    M = {}
    for i, r in enumerate(rk['rank']):
        at = {ix: p for p, ix in enumerate(r)}
        for ix in range(0, max(r) + 1, 7):
            b = ix // BS; M.setdefault(b, json.load(open(os.path.join(d, 'c', f'rk/m{b}.json'))))
            want = at.get(ix, -1)
            if M[b][ix % BS][i] != want: bad += 1
    h = open(os.path.join(d, 'index.html'), encoding='utf-8').read()
    cfg, _, _ = cfg_span(h)
    ok = MARK in h and cfg.get('rks', {}).get('bs') == BS and all(h.count(n) == 1 for _, n in APP)
    print('RKSPLIT CHECK', 'PASS' if not bad and ok else 'FAIL', f'({len(per_set)} sets, {len(per_mat)} mat files, {bad} differ, page patched: {ok})')
    return not bad and ok


if __name__ == '__main__':
    if sys.argv[1] == '--check': sys.exit(0 if check(sys.argv[2]) else 1)
    split(sys.argv[1])
