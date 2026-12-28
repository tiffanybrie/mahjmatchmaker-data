#!/usr/bin/env python3
"""TABLE VIEW WALLS BACKLOG, step 2 (docs/fym/BACKS-BACKLOG-PLAN.md): cut the wall patches and build the release.
Reads the live index ($WORK/build/index.html, which must be the version live.json names) and $WORK/backs/decisions/<slug>.json
(BACKS-CHECK-BRIEF.md). For a "found" set: crops the marked box from the full-size photo (real pixels only, nothing recoloured),
saves <tag>/patch-<slug>.webp in the next release folder and points D.tv.backs[slug].p at it (V<n>PIN/ placeholder).
For a "none" set: an exception with the written reason in config/fym-backs-exceptions.json.
Either way the set leaves the frozen backlog (it may only shrink). Writes summary.json + state.json like build.py, so gate.sh,
qa.py and publish.py run unchanged. Usage: python3 scripts/fym/auto/backs_build.py "<batch label>" """
import os, sys, json, glob, shutil, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from PIL import Image

LABEL = sys.argv[1] if len(sys.argv) > 1 else 'Table view walls'
W = WORK; BK = W + '/backs'
h, i, end, D = load(W + '/build/index.html'); OLDV = version(h); NEWV = bump(OLDV); FOLD = folder(NEWV); TAG = tag(NEWV)
_cfg, _, _ = cfg_span(h); _rk = get(_cfg['rkb'][0] + _cfg['rk'], 120)   # the live page's own rankings (Dec 22, see below)
_RK = json.loads(_rk); assert len(_RK['rank']) == len(D['sets']), ('rk.json does not match the page', len(_RK['rank']), len(D['sets']))
NUM = NEWV.replace('.', ''); PIN = f'V{NUM}PIN/'; RAW = f'V{NUM}RAW/'
OUT = W + '/out/' + FOLD; shutil.rmtree(W + '/out', ignore_errors=True); os.makedirs(OUT + '/' + TAG)
EXC = jload(REPO + 'config/fym-backs-exceptions.json'); TODAY = now().date().isoformat()
CANDS = {r['slug']: r for r in jload(BK + '/cands.json')}
B = D['tv']['backs']; done, excs, refused = [], [], []
for f in sorted(glob.glob(BK + '/decisions/*.json')):
    d = jload(f); sl = d['slug']; r = CANDS.get(sl)
    recut = sl not in EXC['backlog']   # a re-cut of a bad patch (Dec 18): file gets a new name so old removal scripts cannot match it
    if sl not in B or not r: refused.append(f'{sl}: not a tile set in this build'); continue
    fn = f'patch-{sl}-r{NUM}.webp' if recut else f'patch-{sl}.webp'
    name = f"{r['brand']} {r['name']}"
    if d.get('none'):
        why = d.get('why') or ''
        if len(why) < 12: refused.append(f'{sl}: none without a reason'); continue
        EXC['exceptions'][sl] = {'reason': why, 'by': 'Table view walls backlog ' + LABEL, 'date': TODAY}
        if recut: B[sl].pop('p', None)   # a bad patch with no clean replacement goes back to the plain colour
        excs.append({'slug': sl, 'name': name, 'why': why})
    elif d.get('quads') or d.get('sprite'):   # Dec 28 2026: TILTED backs, straightened (scripts/fym/auto/back_warp.py). Small is fine: a wall tile is
        # about 40 px on a phone, so a real back of 55 px+ always beats flat colour. sprite = one whole back with a logo in the middle.
        import back_warp as _bw, io as _io
        ph = f"{BK}/img/{sl}/{d['photo']}.jpg"; ins = d.get('inset', .12); qs = d.get('quads') or [d['sprite']]
        small = min(_bw.px_short(Image.open(ph).size, q, ins) for q in qs)
        if small < 55: refused.append(f'{sl}: straightened back only {small:.0f} px wide (55 is the floor)'); continue
        p = _bw.sheet(ph, qs, ins); _b = _io.BytesIO(); p.save(_b, 'WEBP', quality=86); _bytes = _b.getvalue()
        if not d.get('looked'): refused.append(f'{sl}: no "looked" note: open the cut back AND a Table view render first'); continue
        open(f'{OUT}/{TAG}/{fn}', 'wb').write(_bytes); B[sl].pop('s', None); B[sl].pop('p', None)
        B[sl]['s' if d.get('sprite') else 'p'] = PIN + f'{TAG}/{fn}'
        import hashlib as _hl; _okp = REPO + 'config/fym-wall-patch-ok.json'; _ok = jload(_okp); _ok.setdefault('ok', {})[sl] = {'sha256': _hl.sha256(_bytes).hexdigest(), 'why': d['looked'], 'by': 'Main, by eye', 'date': TODAY}; jsave(_okp, _ok)
        if d.get('b'): B[sl]['b'] = d['b']
        done.append({'slug': sl, 'name': name, 'photo': d['photo'], 'size': list(p.size), 'look': d.get('look', ''), 'src': r['photos'][ord(d['photo']) - 97]['src']})
    elif d.get('boxes'):   # four single backs -> 2x2 feathered sheet (the Nov 20 method), 300x400
        sys.path.insert(0, REPO + 'builder/table_view'); from patch_sheet_nov20 import sheet
        ph = f"{BK}/img/{sl}/{d['photo']}.jpg"; W_, H_ = Image.open(ph).size
        bx = [[int(b[0] * W_), int(b[1] * H_), int(b[2] * W_), int(b[3] * H_)] for b in d['boxes']]
        if len(bx) != 4 or min(min(b[2] - b[0], b[3] - b[1]) for b in bx) < 80: refused.append(f'{sl}: boxes must be 4, each 80 px+'); continue
        p = sheet(ph, bx); import io as _io; _b = _io.BytesIO(); p.save(_b, 'WEBP', quality=82); _bytes = _b.getvalue()
        sys.path.insert(0, REPO + 'scripts/checks'); import wall_patch_check as _wpc; _why = _wpc.bad(p)   # sheets are machine-checked too
        open(f'{OUT}/{TAG}/{fn}', 'wb').write(_bytes)
        if _why and not _wpc.passed_by_eye(sl, _bytes): refused.append(f'{sl}: sheet {_why} (look at {OUT}/{TAG}/{fn})'); continue
        B[sl]['p'] = PIN + f'{TAG}/{fn}'
        done.append({'slug': sl, 'name': name, 'photo': d['photo'], 'size': list(p.size), 'look': d.get('look', ''), 'src': r['photos'][ord(d['photo']) - 97]['src']})
    else:
        im = Image.open(f"{BK}/img/{sl}/{d['photo']}.jpg").convert('RGB'); x0, y0, x1, y1 = d['box']
        p = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
        if p.width > 3.6 * p.height: cx = p.width // 2; hw = int(1.8 * p.height); p = p.crop((cx - hw, 0, cx + hw, p.height))
        if p.height > 3.6 * p.width: cy = p.height // 2; hh = int(1.8 * p.width); p = p.crop((0, cy - hh, p.width, cy + hh))
        if min(p.size) < 100: refused.append(f'{sl}: crop {p.size} under 100 px'); continue
        # Dec 24 (QA HOLD 1.25.43, YOLO Journey to the West): a crop of a tile in shadow came out grey-olive on a cream set and
        # passed every check. A shadowed crop is much darker AND much less colourful than the set's recorded back colour.
        # Calibrated on 70 shipped patches: the shadowed one was L -27 with 54% of the chroma; no good patch was below L -18 with
        # under 75% chroma (Jeweled Purple is L -26 but MORE colourful). Override only with a written "colour_ok" in the decision.
        _rc = B[sl].get('b') if isinstance(B[sl].get('b'), str) else None
        if _rc and not d.get('colour_ok'):
            def _lab(rgb):
                import numpy as _n
                c = _n.array(rgb, dtype=float) / 255; c = _n.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
                x, y, z = _n.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]) @ c / _n.array([0.95047, 1, 1.08883])
                f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
                return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))
            import numpy as _n
            _pl = _lab(_n.asarray(p, dtype=float).reshape(-1, 3).mean(0)); _bl = _lab([int(_rc.lstrip('#')[k:k + 2], 16) for k in (0, 2, 4)])
            _dl = _pl[0] - _bl[0]; _cr = (_n.hypot(*_pl[1:]) + 1) / (_n.hypot(*_bl[1:]) + 1)
            if _dl < -18 and _cr < 0.75: refused.append(f'{sl}: crop looks shadowed (L {_dl:.0f}, {_cr:.0%} of the colour of {_rc}): pick a lit back, or write "colour_ok" with why'); continue
        k = min(1.0, 400 / max(p.size)); k = min(1.0, max(k, 120 / min(p.size)))   # longest side 400, shortest never under 120
        if k < 1: p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        import io as _io; _b = _io.BytesIO(); p.save(_b, 'WEBP', quality=82); _bytes = _b.getvalue()   # the exact bytes that ship
        sys.path.insert(0, REPO + 'scripts/checks'); import wall_patch_check as _wpc; _why = _wpc.bad(p)   # Dec 18 (Tiffany 6:27am): ONE tile back, machine-checked
        if _why and not _wpc.passed_by_eye(sl, _bytes): refused.append(f'{sl}: {_why} (if it IS one busy tile back: look at {OUT}/{TAG}/{fn} and record its sha256 in config/fym-wall-patch-ok.json)'); open(f'{OUT}/{TAG}/{fn}', 'wb').write(_bytes); continue
        open(f'{OUT}/{TAG}/{fn}', 'wb').write(_bytes); B[sl]['p'] = PIN + f'{TAG}/{fn}'
        done.append({'slug': sl, 'name': name, 'photo': d['photo'], 'size': list(p.size), 'look': d.get('look', ''), 'src': r['photos'][ord(d['photo']) - 97]['src']})
    EXC['backlog'].pop(sl, None)
    if recut and not d.get('none'): EXC['exceptions'].pop(sl, None)   # re-cut: the 'patch removed' exception is no longer needed
if refused: sys.exit('BACKS BUILD REFUSED (nothing written):\n  ' + '\n  '.join(refused))
# Dec 28 2026 (Tiffany 2:28pm "Low resolution tile photos too"): the Aerial view's tile circle drew the 170 px pile thumbnail; now the full photo.
_fixn = 0
for _a, _b in (('class="onmat" src="${pile(set())}"', 'class="onmat" src="${tileFull(set())||pile(set())}"'), ('class="onmat" src="${pile(s)}"', 'class="onmat" src="${tileFull(s)||pile(s)}"')):
    _fixn += h.count(_a); h = h.replace(_a, _b)
# Dec 28 2026 (Tiffany 3:40pm, Miss Mahjong racks): $WORK/backs/racks.json {rack key: {"cut": single-rack png, "hx": colour, "n": name}} ->
# TVD.rk + TVD.ro (one clean horizontal rack, usable in Table view), corrected colour and name.
# Dec 28 2026: a partner with an affiliate link but no code yet still earns by its link (Fait a Main sat 10 weeks on plain links)
_afn = 0; _dead = jload(REPO + 'config/link-routes.json').get('dead_product_links') or {}
for _h, _q in (jload(REPO + 'config/link-routes.json').get('plain_affiliate') or {}).items():
    for _t in ('mats', 'racks', 'tiles'):
        for _v in D[_t].values():
            _u = _v.get('u') or ''
            if _u in _dead: _u = _v['u'] = _dead[_u]   # product page gone from the store: open the shop, not a 404
            if _h in _u and _q not in _u: _v['u'] = _u + ('&' if '?' in _u else '?') + _q; _afn += 1
if _afn: print('affiliate links added:', _afn)
_rj = jload(BK + '/racks.json', {}) or {}; _rn = []
for _k, _r in _rj.items():
    assert _k in D['racks'], _k
    if _r.get('hx'): D['racks'][_k]['hx'] = _r['hx']
    if _r.get('n'): D['racks'][_k]['n'] = _r['n']
    if _r.get('rf'): D['racks'][_k]['rf'] = _r['rf']
    if _r.get('cut'):
        _im = Image.open(_r['cut']).convert('RGBA'); _im.thumbnail((900, 900), Image.LANCZOS); _f = 'rack-' + re.sub(r'[^a-z0-9]+', '-', _k.lower()) + '.webp'
        import io as _io2, base64 as _b64; _bb = _io2.BytesIO(); _im.save(_bb, 'WEBP', quality=88); D['tv']['ro'][_k] = 'data:image/webp;base64,' + _b64.b64encode(_bb.getvalue()).decode()   # inline like every other rack (gate [146] reads data: urls)
        D['tv']['rk'][_k] = 1; D['tv']['rkw'].pop(_k, None)
    _rn.append(D['racks'][_k]['n'])
# same day, her rule: when the mat's own brand makes a rack that fits the mat as well as the best one, use the brand's rack
_a = "const top=all.filter(x=>x[0]<=all[0][0]+6).slice(0,3);"; _b = "const own=all.find(x=>x[0]<=all[0][0]+8&&R[x[1]].bn===M[mat].bn&&!OOS('r',x[1]));if(own)return own[1];/*Dec 28: equal fit = the mat brand's own rack*/"
if _b not in h: assert h.count(_a) == 1, 'pickRack changed'; h = h.replace(_a, _b + _a)
# Dec 28 2026 (Tiffany 3:54pm: "this is a blonde tortoise. It should be bringing in blonde tortoise racks ... amber or classic tortoise racks, and that's not a
# good look"): a BLONDE tortoise tile set opens Table view on her brand's blonde tortoise racks, and never auto-picks an amber/dark tortoise rack (brand lock included).
_blsets = {'miss-miss-darling-tortoise': ['missmahjong.com/blonde-tortoise-and-brass-acrylic-racks', 'missmahjong.com/blonde-tortoise-classic-acrylic-racks']}
_blsets = {s_: k_ for s_, k_ in _blsets.items() if any(x['slug'] == s_ for x in D['sets'])}
for _v in _blsets.values():
    for _k in _v: assert _k in D['tv']['rk'], ('blonde rack cannot be drawn', _k)
_dark = [k for k, r in D['racks'].items() if not r.get('hid') and not re.search(r'blond', r['n'], re.I) and (re.search(r'tortoise|hawksbill', r['n'], re.I) or 'tortoise' in (r.get('rf') or []))]
if _blsets and 'const BLT=' not in h:
    assert h.count('const TFR={') == 1 and h.count('function rkScore(k,s,mat){') == 1, 'pickRack changed (TFR/rkScore)'
    h = h.replace('const TFR={', 'const TFR={' + ''.join(json.dumps(k) + ':' + json.dumps(v) + ',' for k, v in _blsets.items()))
    h = h.replace('function rkScore(k,s,mat){', 'const BLT=' + json.dumps(list(_blsets)) + ',DKT=' + json.dumps(_dark) + ';/*Dec 28: blonde tortoise tiles never auto-pick an amber or dark tortoise rack*/\nfunction rkScore(k,s,mat){if(s&&BLT.includes(s.slug)&&DKT.includes(k))return 200;')
# sharper tile photos: $WORK/backs/photos.json {slug: local file} -> the set's main photo, longest side up to 1600 px
_ph = jload(BK + '/photos.json', {}) or {}; _phn = []
for _sl, _f in _ph.items():
    _s = next((x for x in D['sets'] if x['slug'] == _sl), None)
    if not _s: continue
    _im = Image.open(_f).convert('RGB'); _im.thumbnail((1600, 1600), Image.LANCZOS); _im.save(f'{OUT}/{TAG}/full-{_sl}.jpg', quality=88)
    D['tiles'][_s['tile']]['full'] = PIN + f'{TAG}/full-{_sl}.jpg'; _phn.append(_sl)
    _tfp = REPO + 'builder/fym_flags/tile_photo_flags.json'; _tf = jload(_tfp)   # gate [3c]: the checked photo is the one shown
    if _sl in _tf: _tf[_sl]['photo'] = D['tiles'][_s['tile']]['full']; _tf[_sl]['note'] = f'{NEWV}: sharper copy of the same store photo'; jsave(_tfp, _tf)
h = h.replace(f'Find Your Mat-ch {OLDV}', f'Find Your Mat-ch {NEWV}')
h = dump(h, i, end, D)
# FYM split (Dec 19): a walls release ships in the split form too (rankings per set, catalog by brand), with its own c/rk + c/d files:
# the page's sidecar base moves to this release folder, so its changed tables are the ones it loads.
_m = re.search(r'/\*FYMLAZY\*/.*?var W=window,CFG=(\{.*?\});\n', h, re.S); _cfg = json.loads(_m.group(1)); _cfg['rkb'] = [PIN + 'c/', RAW + 'c/']
h = h[:_m.start(1)] + json.dumps(_cfg, separators=(',', ':'), ensure_ascii=False) + h[_m.end(1):]
os.makedirs(OUT + '/c', exist_ok=True); # Dec 22 (1.25.40 gate [107]): the workspace rk.json was a day older than the page (1.25.38 rankings under the 1.25.39 page; the
# 46 mats added in 1.25.39 would have lost their mat-door order). Read the rankings the page itself names, as prep does.
open(OUT + '/c/rk.json', 'w').write(_rk); open(W + '/build/c/rk.json', 'w').write(_rk)
open(OUT + '/index.html', 'w', encoding='utf-8').write(h)
sys.path.insert(0, REPO + 'builder'); import fym_rksplit, fym_dsplit
fym_rksplit.split(OUT); assert fym_rksplit.check(OUT); fym_dsplit.split(OUT); assert fym_dsplit.check(OUT)
jsave(REPO + 'config/fym-backs-exceptions.json', EXC)
notes = [f"Table view walls ({LABEL}): {len(done)} tile sets now draw their walls from a real photo of their own tile backs"]
notes += [f"{x['name']}: no real back photo, plain colour kept ({x['why']})" for x in excs]
if _fixn: notes.append('Aerial view: the tile circle now uses the full-size tile photo instead of a 170 px thumbnail')
if _rn: notes.append('Racks now shown as one clean rack in Table view, or with corrected colour: ' + ', '.join(_rn))
if _phn: notes.append(f'{len(_phn)} tile sets have a sharper main photo')
SUM = dict(version=NEWV, previous=OLDV, date=TODAY, kind='backs', label=LABEL, added=[], stock=[], held=[], rejected=[], counts={},
           backs=done, backs_exceptions=excs, notes=notes,
           row=f"TABLE VIEW WALLS {LABEL}: {len(done)} sets get real back patches, {len(excs)} written exceptions; frozen backlog now {len(EXC['backlog'])}.")
jsave(W + '/summary.json', SUM)
s_ = state(); s_.update(live=OLDV, built=NEWV, folder=FOLD, tag=TAG, pin=PIN, raw=RAW, built_at=now().isoformat(timespec='seconds'))
for k in ('shipped', 'shipped_at', 'index', 'commits', 'verified'): s_.pop(k, None)
save_state(s_)
print(f'BUILT {NEWV} ({FOLD}): {len(done)} patches, {len(excs)} exceptions, backlog {len(EXC["backlog"])} left')
