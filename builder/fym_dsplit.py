#!/usr/bin/env python3
"""FYM split, step 2 (docs/fym/SPLIT-PLAN-dec18.md): catalog by brand + search index.

Before: index.html carried the whole catalog object D inline (4.9 MB raw of a 5.4 MB page): every visitor's phone downloaded and parsed
every mat, rack, ranking id list and Table view table before the first card drew.
After: index.html keeps only what the first screen reads (tile sets, tiles, small tables). The rest moves to c/d/ next to the page:
  c/d/m-<brand>.json   one brand's mats (catalog by brand; a new big catalog adds one file)
  c/d/mx.json          search index: every mat id with its brand file, name, brand, also-known-as and hidden flag (search reads this,
                       so a search only loads the brands it hits)
  c/d/racks.json, c/d/order.json, c/d/tso.json, c/d/tv.json (Table view tables the first screen does not read)
The page asks for them right after the first screen's photos (async), and a screen that needs one before it arrived loads it then
(synchronously, the same way the per-set ranking files of step 1 load). D.mats / D.racks are Proxies over objects filled by brand,
so the app code reads M[id], Object.keys(M), `id in M` exactly as before (key order is the original order).

Shopper-facing: nothing changes. Same data, same order, same decks; only when it downloads.

Tools: the page's `const D=` no longer holds the catalog. Any tool must read it through unsplit() (or builder/fym_fastload.rehydrate,
or scripts/fym/fym_d.py), which rebuilds the step-1 page byte for byte (selftest proves it). A naive `const D=` parse fails loudly
(`const D=FYMLAZY.dfull(` is not JSON), never silently short.

usage: fym_dsplit.py <release dir>            split in place (after fym_rksplit; idempotent)
       fym_dsplit.py --check <release dir>    unsplit(split) == the step-1 page, every file present, sizes
       fym_dsplit.py --unsplit <release dir> <out.html>
"""
import sys, os, json, re, gzip

MARK = '/*FYMD2*/'
DEC = json.JSONDecoder()
TV_INLINE = ['rtl', 'rto', 'sz', 'rw', 'pr']          # Table view tables the start screen reads (measured Dec 19 on 1.25.28)
LAZY = ['racks', 'order', 'tso']                      # whole-file lazy tops (mats is per brand, tv per key)
LF = [('sets', 'setf.json', ['m']), ('tiles', 'tilef.json', ['full', 'u', 'u0', 'dc', 'src', 'u_plain'])]   # lazy fields: start screen never reads them
MFIX = "D.sets.forEach(s=>{if(!(s.album||s.sb))s.m=[];});D.sets.forEach(s=>{const o=(D.ao||{})[s.slug];if(!o||!s.m.length)return;const P=new Map(o.map((k,i)=>[k,i])),I=new Map(s.m.map((x,i)=>[x[0],i]));s.m.sort((a,b)=>(P.has(a[0])?P.get(a[0]):1e6+I.get(a[0]))-(P.has(b[0])?P.get(b[0]):1e6+I.get(b[0])));});"
J = lambda v: json.dumps(v, separators=(',', ':'), ensure_ascii=False)

RT = r''' /* catalog by brand (split step 2) */
 /*FYMD2*/ var DS=CFG.ds,DD=null,DLD={},MT={},MXR=null,MXI=null,MLD={},MALL=false,MDEL={},MKC=null,MKV=0,RT0={},RLD=false,TVL=false,WGK=null,dP=null;
 function dGet(f){return rkSyncGet('d/'+f);}
 function mx(){return MXR||(MXR=dGet(DS.mx).r);}
 function mxi(){if(MXI)return MXI;MXI={};var r=mx();for(var i=0;i<r.length;i++)MXI[r[i][0]]=r[i];return MXI;}
 function mfile(fi,o){if(MLD[fi])return;o=o||dGet(DS.mats[fi]);if(MLD[fi])return;MLD[fi]=1;for(var k in o)if(!(k in MT)&&!MDEL[k])MT[k]=o[k];MKC=null;
  for(var i=0;i<DS.mats.length;i++)if(!MLD[i])return;MALL=true;}
 function mbundle(o){if(!DS.mall)return;var miss=0;for(var i=0;i<DS.mats.length;i++)if(!MLD[i]&&DS.so.indexOf(i)<0)miss++;if(!miss)return;o=o||dGet(DS.mall);
  for(var k in o)if(!(k in MT)&&!MDEL[k])MT[k]=o[k];for(var j=0;j<DS.mats.length;j++)if(DS.so.indexOf(j)<0)MLD[j]=1;MKC=null;
  for(var q=0;q<DS.mats.length;q++)if(!MLD[q])return;MALL=true;}
 function mall(){var miss=0;for(var i=0;i<DS.mats.length;i++)if(!MLD[i])miss++;if(miss>1)mbundle();for(var j=0;j<DS.mats.length;j++)if(!MLD[j])mfile(j);MALL=true;}
 function mneed(p){if(MALL||typeof p!=='string'||(p in MT))return;if(DS.mall){mbundle();if(MALL||(p in MT))return;}var r=mxi()[p];if(r&&!MLD[r[1]])mfile(r[1]);}
 function mkeys(){mall();if(MKC&&MKC.v===MKV)return MKC.k;var r=mx(),k=[],s={};for(var i=0;i<r.length;i++)if(Object.prototype.hasOwnProperty.call(MT,r[i][0])){k.push(r[i][0]);s[r[i][0]]=1;}
  for(var x in MT)if(!s[x])k.push(x);MKC={v:MKV,k:k};return k;}
 var MP=new Proxy(MT,{get:function(t,p){var v=t[p];if(v!==undefined||MALL||typeof p!=='string')return v;mneed(p);return t[p];},
  has:function(t,p){mneed(p);return p in t;},ownKeys:function(t){return mkeys();},
  getOwnPropertyDescriptor:function(t,p){mneed(p);return Reflect.getOwnPropertyDescriptor(t,p);},
  set:function(t,p,v){if(!(p in t))MKV++;delete MDEL[p];t[p]=v;return true;},
  deleteProperty:function(t,p){mneed(p);MDEL[p]=1;MKV++;return delete t[p];}});
 function rall(o){if(RLD)return;o=o||dGet(DS.lazy.racks);if(RLD)return;RLD=true;for(var k in o)RT0[k]=o[k];
  if(WGK)for(var i=0;i<WGK.length;i++)if(RT0[WGK[i]])RT0[WGK[i]].im='wg:'+WGK[i];fire('racks');}
 var RP=new Proxy(RT0,{get:function(t,p){if(!RLD&&typeof p==='string')rall();return t[p];},has:function(t,p){rall();return p in t;},
  ownKeys:function(t){rall();return Reflect.ownKeys(t);},getOwnPropertyDescriptor:function(t,p){rall();return Reflect.getOwnPropertyDescriptor(t,p);},
  set:function(t,p,v){rall();t[p]=v;return true;},deleteProperty:function(t,p){rall();return delete t[p];}});
 function lazyProp(o,k,load){Object.defineProperty(o,k,{configurable:true,enumerable:true,get:function(){load();return o[k];},
  set:function(v){Object.defineProperty(o,k,{value:v,writable:true,configurable:true,enumerable:true});}});}
 function settle(o,k,v){var d=Object.getOwnPropertyDescriptor(o,k);if(d&&d.get)Object.defineProperty(o,k,{value:v,writable:true,configurable:true,enumerable:true});}
 function tops(f,o){if(DLD[f])return;o=o||dGet(DS.lazy[f]);if(DLD[f])return;DLD[f]=1;settle(DD,f,o);}
 function tvall(o){if(TVL)return;o=o||dGet(DS.tv);if(TVL)return;TVL=true;for(var i=0;i<DS.tvk.length;i++)settle(DD.tv,DS.tvk[i],o[DS.tvk[i]]);fire('tv');}
 var AFT={},AD={};
 function after(n,f){if(AD[n])return f();(AFT[n]=AFT[n]||[]).push(f);}
 function fire(n){AD[n]=1;var q=AFT[n]||[];AFT[n]=[];for(var i=0;i<q.length;i++)q[i]();}
 function lfLoad(L,o){if(L.done)return;o=o||dGet(L.f);if(L.done)return;L.done=1;var X=DD[L.top];
  if(Array.isArray(X)){for(var i=0;i<X.length;i++)if(o[i])for(var f in o[i])settle(X[i],f,o[i][f]);}else{for(var k in o)if(X[k])for(var f2 in o[k])settle(X[k],f2,o[k][f2]);}
  fire(L.top);}
 function dfull(D){if(!DS)return D;DD={};var lz={};(DS.lf||[]).forEach(function(L){lz[L.top]=1;});['sets','tiles'].forEach(function(n){if(!lz[n])AD[n]=1;});
  (DS.lf||[]).forEach(function(L){var X=D[L.top],ks=Array.isArray(X)?null:Object.keys(X),n=ks?ks.length:X.length;
   for(var i=0;i<n;i++){var it=ks?X[ks[i]]:X[i];if(!it||typeof it!=='object')continue;for(var j=0;j<L.fields.length;j++)if(L.fields[j] in it)lazyProp(it,L.fields[j],function(){lfLoad(L);});}});
  for(var i=0;i<DS.keys.length;i++){var k=DS.keys[i];
   if(k==='mats')DD.mats=MP;else if(k==='racks')DD.racks=RP;else if(DS.lazy[k])lazyProp(DD,k,(function(k){return function(){tops(k);};})(k));else DD[k]=D[k];}
  if(DD.tv){var tv={};for(var j=0;j<DS.tvo.length;j++){var q=DS.tvo[j];if(DS.tvk.indexOf(q)>=0)lazyProp(tv,q,function(){tvall();});else tv[q]=D.tv[q];}DD.tv=tv;}
  return DD;}
 /* brands with a code (BCODE) and rack cut-outs (wg:) without reading the catalog at start */
 function bc(){return (DS.bc||[]).map(function(b){return {bn:b,pa:1};});}
 function wg(k){if(!DS||DS.wg.indexOf(k)<0)return;(WGK=WGK||[]).push(k);if(RLD&&RT0[k])RT0[k].im='wg:'+k;
  Object.defineProperty(store,'wg:'+k,{configurable:true,enumerable:true,get:function(){var v=DD.tv.ro[k];Object.defineProperty(store,'wg:'+k,{value:v,writable:true,configurable:true,enumerable:true});return v;},
   set:function(v){Object.defineProperty(store,'wg:'+k,{value:v,writable:true,configurable:true,enumerable:true});}});}
 /* search reads the index; a hit's brand loads only when its card draws */
 function mids(){return MALL?mkeys():mx().map(function(r){return r[0];});}
 function mrow(id){if(MALL||(id in MT))return MT[id]||{hid:1};var r=mxi()[id];return r?{n:r[2],bn:r[3],ak:r[4],hid:r[5]}:{hid:1};}
 function dJ(rel){var B=(CFG.rkb||CFG.bases).map(function(b){return b+'d/';}),t=0;
  function go(){var b=B[t%B.length];t++;return fetch(b+rel,{cache:'force-cache'}).then(function(r){if(!r.ok)throw r.status;return r.json();}).catch(function(e){if(t<2*B.length)return new Promise(function(ok){setTimeout(ok,600*t);}).then(go);throw e;});}
  return go();}
 function dPrefetch(){if(dP||!DS||!W.fetch)return dP;var q=[function(){return dJ(DS.mx).then(function(o){MXR=MXR||o.r;});}];
  (DS.lf||[]).forEach(function(L){q.unshift(function(){return L.done?0:dJ(L.f).then(function(o){lfLoad(L,o);});});});
  if(DS.mall)q.push(function(){return MALL?0:dJ(DS.mall).then(function(o){mbundle(o);});});
  else DS.mats.forEach(function(f,i){if(DS.so.indexOf(i)<0)q.push(function(){return MLD[i]?0:dJ(f).then(function(o){mfile(i,o);});});});
  ['order','tso','racks'].forEach(function(k){q.push(function(){return (k==='racks'?RLD:DLD[k])?0:dJ(DS.lazy[k]).then(function(o){if(k==='racks')rall(o);else tops(k,o);});});});
  q.push(function(){return TVL?0:dJ(DS.tv).then(function(o){tvall(o);});});
  var n=0;function run(){if(!q.length)return Promise.resolve();var f=q.shift();return Promise.resolve().then(f).catch(function(){}).then(run);}
  return dP=Promise.all([run(),run(),run(),run()]);}
'''

# (old, new, count): app-code patches, constant both ways so unsplit restores the exact text. Old-form copies have no FYMLAZY -> original code runs.
APP = [
    ("[D.mats,D.racks,D.tiles].forEach(X=>Object.values(X||{})",
     "(window.FYMLAZY&&FYMLAZY.bc?[FYMLAZY.bc(),D.tiles]:[D.mats,D.racks,D.tiles]).forEach(X=>Object.values(X||{})", 1),
    ("const ro=D.tv&&D.tv.ro&&D.tv.ro[k];if(R[k]&&ro){IMG['wg:'+k]=ro;R[k].im='wg:'+k;}",
     "if(window.FYMLAZY&&FYMLAZY.wg&&FYMLAZY.cfg.ds)return FYMLAZY.wg(k);const ro=D.tv&&D.tv.ro&&D.tv.ro[k];if(R[k]&&ro){IMG['wg:'+k]=ro;R[k].im='wg:'+k;}", 1),
    ("const hits=Object.keys(M).filter(id=>{if(M[id].hid)return false;const s=NRM(M[id].n+' '+(M[id].bn||'')+' '+(M[id].ak||''));",
     "const hits=(window.FYMLAZY&&FYMLAZY.mids?FYMLAZY.mids():Object.keys(M)).filter(id=>{const mr=window.FYMLAZY&&FYMLAZY.mrow?FYMLAZY.mrow(id):M[id];if(mr.hid)return false;const s=NRM(mr.n+' '+(mr.bn||'')+' '+(mr.ak||''));", 2),
]
RTP = [  # runtime patches (inside the FYMLAZY script)
    (" /* idle prefetch", RT + " /* idle prefetch", 1),
    ("W.FYMLAZY={tok:tok,", "W.FYMLAZY={dfull:dfull,after:after,dstat:function(){var n=0;for(var i=0;i<DS.mats.length;i++)if(MLD[i])n++;return{brands:DS.mats.length,loaded:n,all:MALL,racks:RLD,tv:TVL};},bc:bc,wg:wg,mids:mids,mrow:mrow,dPrefetch:dPrefetch,tok:tok,", 1),
    ("if(slow()){rkLoad().catch(function(){});return;}", "if(slow()){rkLoad().catch(function(){});dPrefetch();return;}", 1),
    ("then(function(){rkLoad().catch(function(){});});}", "then(function(){rkLoad().catch(function(){});dPrefetch();});}", 1),
    ("if(!RK&&!rkP){rkLoad()", "if(DS&&!dP){dPrefetch().then(function(){sched(step);});return;}if(!RK&&!rkP){rkLoad()", 1),
]
DHEAD_SPLIT = 'const D=FYMLAZY.dfull('
# start-up code that changes data the start screen does not read: it runs when that data arrives (same order, same result)
AFTER = [('sets', re.escape(MFIX)),
         ('racks', re.escape("((D.tv&&D.tv.rw)||[]).forEach(k=>{if(R[k]){const rf=R[k].rf||[];if(!rf.includes('white'))R[k].rf=[...rf,'white'];}});")),
         ('tv', r'TVD\.ro=TVD\.ro\|\|\{\};(?:TVD\.ro\["[^"]+"\]="[^"]*";)*')]
APRE = "(window.FYMLAZY&&FYMLAZY.after&&FYMLAZY.cfg.ds?FYMLAZY.after:function(n,f){f()})('"
ASUF = '});/*FYMA*/'
RO_OLD = "const ro=D.tv&&D.tv.ro&&D.tv.ro[k];if(R[k]&&ro){IMG['wg:'+k]=ro;R[k].im='wg:'+k;}"


def cfg_span(h):
    m = re.search(r'/\*FYMLAZY\*/.*?var W=window,CFG=(\{.*?\});\n', h, re.S)
    return json.loads(m.group(1)), m.start(1), m.end(1)


def slug(b):
    s = re.sub(r'[^a-z0-9]+', '-', (b or 'other').lower().replace('&', 'and').replace('à', 'a').replace('é', 'e')).strip('-')
    return s or 'other'


def build(h):
    """step-1 page text -> (split page text, {relpath: obj})"""
    assert MARK not in h and '/*FYMRK2*/' in h, 'needs a step-1 (rankings by set) page'
    i = h.index('const D=') + 8; D, e = DEC.raw_decode(h, i)
    files = {}
    brands, bf = [], {}
    for k, m in D['mats'].items():
        b = slug(m.get('bn'))
        if b not in bf: bf[b] = len(brands); brands.append(b); files[f'd/m-{b}.json'] = {}
        files[f'd/m-{b}.json'][k] = m
    files['d/m-all.json'] = {k: m for k, m in D['mats'].items()}   # the regular catalog in one file: full-list screens and the background download
    mx = {'r': [[k, bf[slug(m.get('bn'))], m.get('n') or '', m.get('bn') or '', m.get('ak') or '', 1 if m.get('hid') else 0] for k, m in D['mats'].items()]}
    files['d/mx.json'] = mx
    for k in LAZY: files[f'd/{k}.json'] = D[k]
    tvk = [k for k in D['tv'] if k not in TV_INLINE]
    files['d/tv.json'] = {k: D['tv'][k] for k in tvk}
    bc = []
    for X in (D['mats'], D['racks']):
        for o in X.values():
            if o and o.get('bn') and not o.get('hid') and o.get('pa') and not o.get('nc') and o['bn'] not in bc: bc.append(o['bn'])
    m_ro = re.search(r'\((\[[^\]]*\])\)\.forEach\(k=>\{' + re.escape(RO_OLD), h)
    wg = [k for k in json.loads(m_ro.group(1)) if D['racks'].get(k) and (D['tv'].get('ro') or {}).get(k)]
    slim = json.loads(J({k: v for k, v in D.items() if k != 'mats' and k not in LAZY and k != 'tv'}))
    lf = []
    for top, fn, fields in LF:
        X = slim[top]; items = list(enumerate(X)) if isinstance(X, list) else list(X.items())
        data = [None] * len(X) if isinstance(X, list) else {}
        for key, it in items:
            got = {f: it[f] for f in fields if f in it}
            if got:
                data[key] = got
                for f in got: it[f] = 0
        files['d/' + fn] = data; lf.append({'top': top, 'f': fn, 'fields': fields})
    slim = {k: slim[k] if k in slim else D[k] for k in D if k != 'mats' and k not in LAZY}
    slim['tv'] = {k: D['tv'][k] for k in D['tv'] if k in TV_INLINE}
    out = h[:i - 8] + DHEAD_SPLIT + J(slim) + ')' + h[e:]
    for o, n, c in APP + RTP:
        assert out.count(o) == c, ('patch site not found', o[:60], out.count(o))
        out = out.replace(o, n)
    for name, rx in AFTER:
        ms = list(re.finditer(rx, out)); assert len(ms) == 1, ('start-up patch site not found once', name, len(ms))
        m = ms[0]; out = out[:m.start()] + APRE + name + "',()=>{" + m.group(0) + ASUF + out[m.end():]
    cfg, a, b = cfg_span(out)
    cfg['ds'] = {'v': 1, 'keys': list(D), 'mats': [f'm-{b_}.json' for b_ in brands], 'so': [], 'mx': 'mx.json', 'mall': 'm-all.json',
                 'lazy': {k: f'{k}.json' for k in LAZY}, 'tv': 'tv.json', 'tvk': tvk, 'tvo': list(D['tv']), 'bc': bc, 'wg': wg, 'lf': lf}
    out = out[:a] + J(cfg) + out[b:]
    return out, files


def unsplit_text(h, read):
    """split page text + read(relpath)->obj  ->  the step-1 page text (byte for byte)."""
    if MARK not in h: return h
    cfg, a, b = cfg_span(h); ds = cfg.pop('ds')
    h = h[:a] + J(cfg) + h[b:]
    n_a = h.count(APRE)
    h = re.sub(re.escape(APRE) + r"\w+',\(\)=>\{(.*?)" + re.escape(ASUF), lambda m: m.group(1), h, flags=re.S)
    assert n_a == len(AFTER) and APRE not in h, ('start-up wrappers', n_a)
    for o, n, c in reversed(APP + RTP):
        assert h.count(n) == c, ('patch not found for unsplit', n[:60])
        h = h.replace(n, o)
    i = h.index(DHEAD_SPLIT) + len(DHEAD_SPLIT); slim, e = DEC.raw_decode(h, i)
    assert h[e] == ')'
    mats = {}
    for r in read('d/' + ds['mx'])['r']: mats[r[0]] = None
    for f in ds['mats']:
        for k, v in read('d/' + f).items(): mats[k] = v
    assert all(v is not None for v in mats.values()), 'a mat in the search index is in no brand file'
    tvl = read('d/' + ds['tv'])
    for L in ds.get('lf', []):
        data = read('d/' + L['f']); X = slim[L['top']]
        for key, got in (enumerate(data) if isinstance(data, list) else data.items()):
            if got:
                for f, v in got.items(): X[int(key) if isinstance(X, list) else key][f] = v
    D = {}
    for k in ds['keys']:
        if k == 'mats': D[k] = mats
        elif k in ds['lazy']: D[k] = read('d/' + ds['lazy'][k])
        elif k == 'tv': D[k] = {q: (tvl[q] if q in ds['tvk'] else slim['tv'][q]) for q in ds['tvo']}
        else: D[k] = slim[k]
    return h[:i - len(DHEAD_SPLIT)] + 'const D=' + J(D) + h[e + 1:]


def reader_dir(d):
    return lambda rel: json.load(open(os.path.join(d, 'c', rel), encoding='utf-8'))


def unsplit(h, d): return unsplit_text(h, reader_dir(d))


def split(d):
    P = os.path.join(d, 'index.html'); h = open(P, encoding='utf-8').read()
    if MARK in h:
        print('dsplit: already split'); return
    out, files = build(h)
    os.makedirs(os.path.join(d, 'c', 'd'), exist_ok=True)
    for rel, v in files.items(): open(os.path.join(d, 'c', rel), 'w', encoding='utf-8').write(J(v))
    back = unsplit(out, d)
    assert back == h, 'unsplit(split(page)) differs from the page'
    open(P, 'w', encoding='utf-8').write(out)
    gz = lambda s: len(gzip.compress(s.encode('utf-8') if isinstance(s, str) else s, 6))
    big = max(files, key=lambda r: os.path.getsize(os.path.join(d, 'c', r)))
    print(f'dsplit: index.html {len(h.encode()) / 1e6:.2f} MB -> {len(out.encode()) / 1e6:.2f} MB raw ({gz(h) / 1e6:.2f} -> {gz(out) / 1e6:.2f} MB gz); '
          f'{len(files)} files in c/d ({len([f for f in files if "/m-" in f and "m-all" not in f])} brand files; biggest {big} {os.path.getsize(os.path.join(d, "c", big)) / 1e3:.0f} KB); unsplit identical')


def check(d):
    h = open(os.path.join(d, 'index.html'), encoding='utf-8').read()
    if MARK not in h: print('DSPLIT CHECK FAIL: page not split'); return False
    cfg, _, _ = cfg_span(h); ds = cfg['ds']
    need = ['d/' + ds['mx'], 'd/' + ds['tv'], 'd/' + ds.get('mall', ds['mx'])] + ['d/' + L['f'] for L in ds.get('lf', [])] + ['d/' + f for f in ds['mats']] + ['d/' + f for f in ds['lazy'].values()]
    miss = [r for r in need if not os.path.exists(os.path.join(d, 'c', r))]
    try:
        back = unsplit(h, d); rb, files = build(back); ok = rb == h and not miss
    except Exception as ex: print('DSPLIT CHECK FAIL:', ex); return False
    for rel, v in files.items():
        if json.load(open(os.path.join(d, 'c', rel), encoding='utf-8')) != json.loads(J(v)): ok = False; print('DIFFERS', rel)
    i = back.index('const D=') + 8; D, _ = DEC.raw_decode(back, i)
    print('DSPLIT CHECK', 'PASS' if ok else 'FAIL', f'({len(D["mats"])} mats in {len(ds["mats"])} brand files, {len(need)} files, missing {miss[:3]}; '
          f'index {len(h.encode()) / 1e6:.2f} MB raw; split(unsplit(page)) identical: {rb == h})')
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--check': sys.exit(0 if check(a[1]) else 1)
    if a[0] == '--unsplit':
        open(a[2], 'w', encoding='utf-8').write(unsplit(open(os.path.join(a[1], 'index.html'), encoding='utf-8').read(), a[1])); sys.exit(0)
    split(a[0])


# ---------------------------------------------------------------- for tools: any page text -> the full step-1 page text
def full_html(h, d=None):
    """h = an FYM index.html text (split or not). d = its release folder, when it is a local unpublished copy.
    Published pages are read through their pinned base (CFG.rkb[0], a jsDelivr URL @<commit>): `git show <commit>:<path>` from this repo
    when the commit is here, else raw GitHub. Unsplit pages come back unchanged."""
    if MARK not in h: return h
    if d and os.path.isdir(os.path.join(d, 'c', 'd')): return unsplit(h, d)
    cfg, _, _ = cfg_span(h)
    m = re.search(r'mahjmatchmaker-data[@/]([0-9a-f]{40})/(site-app/[^/]+/c/)', ' '.join(cfg.get('rkb') or []))
    if not m:   # an unpublished release copy (V<n>PIN/ placeholders): find its folder in the usual places
        v = re.findall(r'Find Your Mat-ch (\d+)\.(\d+)\.(\d+)', h)
        if v:
            fold = f'fym-v{v[0][0]}{v[0][1]}-{v[0][2]}'
            for root in (os.environ.get('FYM_AUTO_WORK', '/tmp/fymauto') + '/out', os.environ.get('FYM_FSP', '/tmp/fymfsp') + '/site-app', '/tmp/fsp/site-app',
                         os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site-app')):
                if os.path.isdir(os.path.join(root, fold, 'c', 'd')): return unsplit(h, os.path.join(root, fold))
    if not m: raise RuntimeError('FYM page is split (catalog by brand) and its c/d files are not reachable: pass its release folder, '
                                 'or unsplit it first: python3 builder/fym_dsplit.py --unsplit <release dir> <out.html>')
    sha, base = m.group(1), m.group(2)
    repo = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import subprocess, urllib.request
    def read(rel):
        r = subprocess.run(['git', '-C', repo, 'show', f'{sha}:{base}{rel}'], capture_output=True)
        if r.returncode == 0: return json.loads(r.stdout.decode('utf-8'))
        u = f'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/{sha}/{base}{rel}'
        return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'fym-tools'}), timeout=60).read().decode('utf-8'))
    return unsplit_text(h, read)
