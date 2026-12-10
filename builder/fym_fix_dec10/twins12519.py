"""FYM 1.25.19 (Dec 10 2026): ONE card per design, on top of live 1.25.18 (fast-load form).
Tiffany's settled rule (docs/ANSWERS.md Nov 8 / Dec 8 12:54 / Dec 10 ~2:25pm + her ~2:30pm correction): a design sold in neoprene AND
leatherette is one visible listing; preview = the neoprene twin; the shop list offers both listings (a labelled Shop button per material,
prices shown when they differ); the sub-line says both materials are available. Spec: config/fym-twins-dec10-v12519.json.
Mechanism reused, not invented: hidden mats (M.hid, filtered everywhere at runtime), the alt sub-line (em.alt), the shop list row.
  * hidden twin: hid + locks.mats hid + mat_photo_flags 'duplicate' (reason in the note); it leaves every rank/cr list in c/rk.json;
    a hidden twin in a set's m list (her picks) points at the kept card (D.sets + locks.sets); D.ao re-derived by album_order.py.
  * kept card: M.tw = [[label, key], ...] (its own listing first), alt = spec alt, no altu. Runtime: the card / in-stock filter call it
    sold out only when every listing is (OOS); the shop list shows one Shop button per listing + a price line when prices differ;
    'Text or email me this list' lists both links.
  * 'same product listed twice' groups (Mahjong Register handle renames, Nov 9): the old key is hidden, no second link (same product).
  * renames: same-name different designs get their store-handle names.
Usage: python3 twins12519.py <build_dir>   (build_dir: index.html = copy of 1.25.18, c/rk.json = copy of fym-v125-18/c/rk.json)
Then: python3 builder/fym_fix_oct21/album_order.py <build_dir>; commit c/rk.json; python3 pin12519.py <index> <assets sha>."""
import sys, os, json, re
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
B = os.path.abspath(sys.argv[1]); P = B + '/index.html'
SPEC = json.load(open(REPO + 'config/fym-twins-dec10-v12519.json'))
PIN, RAW = 'V12519PIN/', 'V12519RAW/'
dec = json.JSONDecoder()
h = open(P).read(); i = h.index('const D=') + 8; D, e = dec.raw_decode(h[i:]); e += i
assert h.count('Find Your Mat-ch 1.25.18') == 1, 'not a 1.25.18 page'
M, O = D['mats'], D['order']; OI = {k: n for n, k in enumerate(O)}
RK = json.load(open(B + '/c/rk.json')); assert len(RK['rank']) == len(D['sets'])
LK = json.load(open(REPO + 'builder/fym_flags/locks.json')); FL = json.load(open(REPO + 'builder/fym_flags/mat_photo_flags.json'))
REASON = {'material twin': 'material twin: one card per design (Tiffany Nov 8 / Dec 8)',
          'same product listed twice': 'same product listed twice: Mahjong Register renamed the handle (config/mr-handle-renames-nov09.json); one card per design (Tiffany Nov 8 / Dec 8)'}
rep = {'hidden': [], 'remap': [], 'dropped_dupe_pick': [], 'lead': [], 'renamed': [], 'locks_hid': 0}


def remap_m(mlist, x, k, where):
    """point x at k in one m list; if k is already there keep the FIRST entry (pointing at k) and drop the other"""
    ix = [n for n, y in enumerate(mlist) if y[0] == x]
    if not ix: return mlist
    ik = [n for n, y in enumerate(mlist) if y[0] == k]
    if ik:
        if ik[0] < ix[0]: out = [y for n, y in enumerate(mlist) if n not in ix]
        else:
            out = []
            for n, y in enumerate(mlist):
                if n in ik: continue
                out.append([k] + y[1:] if n in ix else y)
        rep['dropped_dupe_pick'].append(f"{where}: {M[x]['n']} ({M[x]['bn']}) and its twin were both picks; kept the first, now {k}")
        return out
    rep['remap'].append(f"{where}: {M[x]['n']} ({M[x]['bn']}) {x} -> {k}")
    return [[k] + y[1:] if y[0] == x else y for y in mlist]


hidx = set()
for g in SPEC['groups']:
    k, x = g['keep'], g['hide']
    assert k in M and x in M and not M[k].get('hid') and not M[x].get('hid'), (k, x)
    M[x]['hid'] = True; hidx.add(OI[x]); rep['hidden'].append(f"{g['brand']} | {g['design']}: hid {x} ({g['kind']}), visible {k}")
    if g['kind'] == 'material twin':
        tw = M[k].get('tw') or [[g['labels'][k], k]]
        tw.append([g['labels'][x], x]); M[k]['tw'] = tw
        M[k]['alt'] = SPEC['alt']; M[k].pop('altu', None)
    for s in D['sets']: s['m'] = remap_m(s['m'], x, k, 'D ' + s['slug'])
    for sl, lv in LK['sets'].items():
        if 'm' in lv: lv['m'] = remap_m(lv['m'], x, k, 'locks ' + sl)
    for col, L in D['lead'].items():
        if x in L:
            D['lead'][col] = [k if y == x else y for y in L] if k not in L else [y for y in L if y != x]
            rep['lead'].append(f'{col}: {x} -> {k}')
    if x in LK['mats']: LK['mats'][x]['hid'] = True; rep['locks_hid'] += 1
    FL[x] = {'name': M[x]['n'], 'brand': M[x]['bn'], 'flag': 'duplicate', 'note': f"{REASON[g['kind']]}; FYM 1.25.19 shows {k}"}
for k, n in SPEC['renames'].items():
    if k.startswith('_'): continue
    rep['renamed'].append(f"{M[k]['bn']} | {M[k]['n']} -> {n} ({k})"); M[k]['n'] = n
    if k in LK['mats']: LK['mats'][k]['n'] = n
    if k in FL: FL[k]['name'] = n
# rankings: the hidden twins leave every rank / cr list (no other order change)
for f in ('rank', 'cr'): RK[f] = [[j for j in L if j not in hidx] for L in RK[f]]
# Gate [74] / v96_amazon_holiday.py rule (Tiffany Oct 26 11:16): on a Holiday tile set, an Amazon (ShopMy) mat
# never sits in the first 6 non-pick places of s.cr while a partner holiday mat matches (top 30). Merging twins can shrink that
# window (a hidden twin leaves it; a remapped pick turns the kept card into a pick), so Amazon mats that slid into it move down
# to just after the 6th non-pick place, keeping their own order. Nothing else moves.
_bg = re.search(r'BACKG=(\{.*?\});', h); HOLS = set(json.loads(_bg.group(1)).get('Holiday', [])) if _bg else set()
rep['holiday_shopmy_moved'] = []
for n_, s_ in enumerate(D['sets']):
    if s_.get('hid') or s_['name'] not in HOLS: continue
    L = RK['cr'][n_]; vis = [j for j in L if not M[O[j]].get('hid')]
    if not any(M[O[j]].get('pa') and M[O[j]].get('hol') for j in vis[:30]): continue
    pk = {x[0] if isinstance(x, list) else x for x in (s_.get('m') or [])}
    shop = lambda j: M[O[j]].get('b') == 'Amazon'   # the gate's [74] test; Etsy ShopMy picks keep their 1.25.18 places
    out, held, cnt = [], [], 0
    for j in L:
        if cnt < 6 and shop(j) and not M[O[j]].get('hid') and O[j] not in pk: held.append(j); continue
        out.append(j)
        if not M[O[j]].get('hid') and O[j] not in pk: cnt += 1
        if cnt == 6 and held: out += held; held = []
    out += held
    if out != L:
        rep['holiday_shopmy_moved'].append(f"{s_['name']}: " + ', '.join(M[O[j]]['n'] for j in L if shop(j) and L.index(j) != out.index(j)))
        RK['cr'][n_] = out
json.dump(RK, open(B + '/c/rk.json', 'w'), separators=(',', ':'))
h = h[:i] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + h[e:]

# runtime
def sub(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:90]); h = h.replace(a, b)
sub("function OOS(k,id){const o=k==='m'?M[id]:k==='r'?R[id]:T[id];return !!(o&&(o.oos||o.rt));}",
    "function OOS(k,id){const o=k==='m'?M[id]:k==='r'?R[id]:T[id];return !!(o&&((k==='m'&&o.tw?o.tw.every(t=>!M[t[1]]||M[t[1]].oos):o.oos)||o.rt));}/*v12519 one card per design: sold out only when every listing is*/")
sub("""${o.oos&&!o.rt?' <b class="sob">Sold out</b>':''}${!mat&&UNI""", """${(mat?OOS('m',id):o.oos)&&!o.rt?' <b class="sob">Sold out</b>':''}${!mat&&UNI""")
sub('<div class="tx"><b>${esc(nm)}</b><small>${esc(BDN(o.bn))}</small>', '<div class="tx"><b>${esc(nm)}</b><small>${esc(BDN(o.bn))}</small>${M[id]&&o.tw?TWPR(id):\'\'}')
sub("${o.u?`<a class=\"go\" href=\"${esc(o.u)}\" target=\"_blank\" rel=\"noopener\">${o.rt?'Retired':((o.oos||",
    "${M[id]&&o.tw&&!o.rt?TWGO(id):o.u?`<a class=\"go\" href=\"${esc(o.u)}\" target=\"_blank\" rel=\"noopener\">${o.rt?'Retired':((o.oos||")
sub(r"return `${kind} \u00b7 ${nm} by ${BDN(o.bn)}\n${o.u||", r"return `${kind} \u00b7 ${nm} by ${BDN(o.bn)}\n${o.u&&M[id]&&o.tw&&!o.rt?TWL(id).map(t=>t.l+': '+t.o.u).join('\n'):o.u||")
# r5 (QA Dec 10): on a merged row the TAPPED listing's button is the one marked 'Shopped \u2713' (it was always the row's first button)
sub("const a=r.querySelector('a.go');if(a&&!a.dataset.t0)a.dataset.t0=a.textContent;if(a)a.textContent=on?'Shopped \\u2713':a.dataset.t0;",
    "const W=TWS(),A=[...r.querySelectorAll('a.go')];A.forEach((a,j)=>{if(!a.dataset.t0)a.dataset.t0=a.textContent;const hit=on&&(A.length<2||(W[r.dataset.sid]?W[r.dataset.sid]===a.getAttribute('href'):j===0));a.textContent=hit?'Shopped \\u2713':a.dataset.t0;});")
sub("const r=a.closest('.si');const d=shopDone();if(!d.includes(r.dataset.sid)){d.push(r.dataset.sid);try{sessionStorage.setItem(shopKey(),JSON.stringify(d));}catch(x){}}",
    "const r=a.closest('.si');const d=shopDone();if(!d.includes(r.dataset.sid)){d.push(r.dataset.sid);try{sessionStorage.setItem(shopKey(),JSON.stringify(d));}catch(x){}}if(a.closest('.gos')){const W=TWS();W[r.dataset.sid]=a.getAttribute('href');try{sessionStorage.setItem(shopKey()+':tw',JSON.stringify(W));}catch(x){}}")
sub('.shop{display:grid;gap:6px;grid-template-columns:minmax(0,1fr)}',
    '.shop{display:grid;gap:6px;grid-template-columns:minmax(0,1fr)}.si .gos{display:flex;flex-direction:column;gap:5px;flex:none}.si .gos a.go{text-align:center}.si .tx small.twp{display:block;font-size:12px;color:var(--mute)}.si .tx em.alt{white-space:normal}')
TWJS = ("<script>/*v12519 twins*/function TWL(id){const o=M[id];return (o&&o.tw||[]).map(t=>({l:t[0],k:t[1],o:M[t[1]]})).filter(t=>t.o&&t.o.u);}"
        "const TWM=v=>'$'+String(Math.round(v)===v?v:v.toFixed(2)).replace(/\\B(?=(\\d{3})+(?!\\d))/g,',');"
        "function TWGO(id){return '<span class=\"gos\">'+TWL(id).map(t=>`<a class=\"go\" href=\"${esc(t.o.u)}\" target=\"_blank\" rel=\"noopener\">${t.o.oos?'Sold out \\u00b7 ':''}${esc(t.l.replace(/^Double-sided leatherette$/i,'Double-sided'))} \\u203a</a>`).join('')+'</span>';}"
        "function TWS(){try{return JSON.parse(sessionStorage.getItem(shopKey()+':tw')||'{}');}catch(e){return {};}}"
        "function TWPR(id){const P=TWL(id).map(t=>[t.l,((typeof TVD==='object'&&TVD.pm)||{})[t.k]]).filter(x=>x[1]);if(P.length<2||new Set(P.map(x=>x[1][0])).size<2)return '';return '<small class=\"twp\">'+P.map(x=>esc(x[0])+' '+TWM(x[1][0])).join(' \\u00b7 ')+'</small>';}</script>")
k_ = h.index('/*FYMLAZY*/'); k_ = h.index('</script>', k_) + len('</script>'); h = h[:k_] + TWJS + h[k_:]
cm = re.search(r'CFG=(\{"v":1,"bases":)', h); ci = cm.start(1); cfg, ce = dec.raw_decode(h[ci:]); ce += ci
assert 'fym-v125-18/c/' in cfg['rkb'][0]; cfg['rkb'] = [PIN + 'c/', RAW + 'c/']
h = h[:ci] + json.dumps(cfg, separators=(',', ':'), ensure_ascii=False) + h[ce:]
sub('Find Your Mat-ch 1.25.18', 'Find Your Mat-ch 1.25.19')
open(P, 'w').write(h)
json.dump(LK, open(REPO + 'builder/fym_flags/locks.json', 'w'), indent=1, ensure_ascii=False)
json.dump(FL, open(REPO + 'builder/fym_flags/mat_photo_flags.json', 'w'), indent=1, ensure_ascii=False)
json.dump(rep, open(B + '/twins12519-report.json', 'w'), indent=1, ensure_ascii=False)
print('hidden', len(rep['hidden']), '| m remaps', len(rep['remap']), '| dropped double picks', len(rep['dropped_dupe_pick']), '| lead', len(rep['lead']),
      '| renamed', len(rep['renamed']), '| holiday ShopMy moved', rep['holiday_shopmy_moved'], '| locks hid', rep['locks_hid'], '| merged cards', sum(1 for o in M.values() if o.get('tw')))
