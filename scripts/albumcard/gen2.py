"""Album match cards in the live-album layout (card2.html).
Usage: python3 gen2.py spec.json outdir
spec: {mat_file, mat_crop, code?, max_racks?, mat_racks?:[labels], cards:[{slug,title,col,tile_file,racks:[labels...],bb:[B&B labels],file,code?}]}
Lower left (doc 48 sec. 4) = racks that match the TILES: card['racks'] = Tiffany's approved list
(config/tile-racks-picks.json final_lists), drawn in that order, up to max_racks (4), one copy each, each a
REAL photo (racks.py); B&B is the one generated rack. A rack with no real photo is skipped and reported.
Top right = racks that match the MAT: spec mat_racks (same on every card of a mat book). B&B picks are
colour bars under the B&B logo; any other brand's pick is its real photo under that brand's logo.
Without mat_racks, falls back to the old chart (card['bb'] B&B picks not drawn).
Oct 15 evening (Tiffany): tile set brand logo flag left of the tile photo = spec/card 'tile_brand' (default Oh My Mahjong);
no rack-brand logos on the MAT side (B&B bars and other racks are named in full instead)."""
import json, sys, os, io, re, base64, subprocess
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import racks as RK
R = '/home/claude/mahjmatchmaker-data/'
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); os.makedirs('/tmp/cards2', exist_ok=True)
# Dec 28 2026 (Tiffany 2:09pm, Miss Darling round 2: "The text on all of these match cards is wrong, using the wrong font"): assets/fonts was
# not checked out, Chrome silently drew the title and code band in Times. No font files = no cards.
import re as _re0
_ff = sorted({u for h in ('card2.html', 'card.html') for u in _re0.findall(r'url\(file://([^)]+)\)', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), h)).read())})
_nf = [u for u in _ff if not os.path.exists(u) or os.path.getsize(u) < 2000]
if _nf: sys.exit('REFUSED: the card fonts are not on this machine (cards would come out in Times): ' + ', '.join(_nf) + "\n  fix: git sparse-checkout add '/assets/fonts/'")
# Nov 8 HARD RULE (Tiffany 10:11am): no "NOT A PARTNER : NO CODE" / "NO CODE AT THIS TIME" band on a card with ANY partner piece.
sys.path.insert(0, R + 'scripts/checks'); from card_code_band_check import check_cards as _band_check
_bad = _band_check(spec)
if _bad: sys.exit('REFUSED (card_code_band_check): the code band must be "SAVE WITH CODE : MAHJMATCH" on these cards:\n  ' + '\n  '.join(_bad))
# Nov 8 12:57pm (Tiffany): Tiles & Tablescapes recs are never optional for an album. No TNT search on record = no album cards.
from tnt_check import missing_for_outdir as _tnt_missing
_t = _tnt_missing(out)
if _t: sys.exit(f'REFUSED (tnt_check): album set "{_t}" has no Tiles & Tablescapes search in config/tnt-recs.json. '
                'Search the TNT group first; allowed recs lead the album ("TNT rec · mat · brand").')
# Nov 8 1:37pm (Tiffany, Album Playbook step 0): no album card is built until she has approved the set's tile photo in chat.
from tile_photo_check import missing_for_outdir as _tp_missing, problem as _tp_problem
_tp = _tp_missing(out)
if _tp: sys.exit(f'REFUSED (tile_photo_check): {_tp_problem(_tp)}. Record her yes in config/album-records/{_tp}.json tile_photo.approved_at.')
# Nov 9 1:39-1:43am (Tiffany): (1) blurry/pixelated mat on a live card (Dec 1994 + Festive Plaid); (2) Virora tile insets
# shrunk inside a white box. Gates: card_sharpness (source too small for the crop / soft rendered mat) and tile_fill_check
# (white border band > 3% on the tile inset). Locked filled crops (config/tile-fill-locks.json) replace the padded originals.
import card_sharpness as _CS, tile_fill_check as _TF
_FILL = json.load(open(R + 'config/tile-fill-locks.json'))['files']
LOOSE_FILES_GATE = {v['file'] for v in json.load(open(R + 'assets/tiles/album/index.json')).values() if isinstance(v, dict) and v.get('tile_mode') == 'loose'}
_SOK = _CS.ok_list()
_refuse = []
for _c in spec['cards']:
    if not _c['tile_file'].startswith('data:'):
        _c['tile_file'] = _FILL.get(_c['tile_file'], _c['tile_file'])
        if _c.get('tile_mode') == 'loose' or _c['tile_file'] in LOOSE_FILES_GATE:
            _im = Image.open(R + _c['tile_file'])
            if _im.mode not in ('RGBA', 'LA', 'PA') or min(_im.split()[-1].getextrema()) > 10:
                _refuse.append(f"{_c['file']}: loose tiles need a transparent cut-out, {_c['tile_file']} has none (draws a solid box on the mat)")
        else:
            _tp = _TF.problem(_c['tile_file'])
            if _tp: _refuse.append(f"{_c['file']}: {_c['tile_file']}: {_tp}")
def _mat_size(c):
    m = c.get('mat')
    if m and m.startswith('data:'):
        _im = Image.open(io.BytesIO(base64.b64decode(m.split(',', 1)[1]))); return _im.size
    if spec.get('mat_file'):
        x0, y0, x1, y1 = spec['mat_crop']; return (x1 - x0, y1 - y0)
    return None
for _c in spec['cards']:
    _sz = _mat_size(_c)
    if _sz and _CS.upscale(*_sz) > _CS.MAX_UPSCALE and _c['file'] not in _SOK:
        _refuse.append(f"{_c['file']}: mat source {_sz[0]}x{_sz[1]} is too small for the card (x{_CS.upscale(*_sz):.1f} upscale, max x{_CS.MAX_UPSCALE}): get the brand's full-size photo (Shopify /products/<handle>.json, Etsy il_fullxfull)")
if _refuse: sys.exit('REFUSED (card sharpness / tile fill, Nov 9):\n  ' + '\n  '.join(_refuse))
def uri(im, fmt='JPEG', q=88, maxs=None):
    if isinstance(im, str): im = Image.open(im)
    if maxs: im = im.copy(); im.thumbnail((maxs, maxs))
    b = io.BytesIO()
    if fmt == 'PNG': im.save(b, 'PNG')
    else: im.convert('RGB').save(b, 'JPEG', quality=q)
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()
def lum(h):
    h = h.lstrip('#'); r, g, b = [int(h[k:k+2], 16) for k in (0, 2, 4)]; return .299*r + .587*g + .114*b
tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'card2.html')).read()
logos = json.load(open(R + 'builder/logos/map.json'))
BBLOGO = uri(R + 'builder/logos/' + logos['Bird & Bamboo'], 'PNG')
_nv = spec.get('navy', 'assets/brand/card_navy_logo_v4.png')
if any(x in _nv for x in ('card_navy_logo.png', 'card_navy_logo_v2.png', 'card_navy_logo_v3.png')): sys.exit('REFUSED (Tiffany Nov 25 2:42am): the card logo box carries the unreadable ribbon tagline. Use assets/brand/card_navy_logo_v4.png (Find Your Mat-ch).')
NAVY = uri(R + _nv, 'PNG')  # Nov 6: spec 'navy' = another navy logo box (Juniper: current flame-heart wordmark)
# Nov 23 2026 (Tiffany): SUPERSEDED for new albums: 'I just want all the racks to just be lined up' = every rack the SAME width on the card (true_len False); rack length vs tile size is handled by which racks we recommend, not by drawing them shorter.
# Nov 6 (Tiffany, Juniper round 3): spec 'true_len' -> every rack with a known length (config/rack-lengths.json) is drawn at its
# REAL relative length: the rack body (trough, measured by rack_body.py) = inches / 18.5 x the old body length.
TL = json.load(open(R + 'config/rack-lengths.json'))['inches'] if spec.get('true_len') else {}
from rack_body import body as _body
MAT = uri(Image.open(R + spec['mat_file']).convert('RGB').crop(tuple(spec['mat_crop'])), maxs=1400) if spec.get('mat_file') else None
def nowood(x):  # Nov 26 (Tiffany): rack names on cards drop the word Wood ("Bam Bird Boutique Lagoon")
    return x[:-5] if x.endswith(' Wood') else x
BRANDS = {'Middle & Main': 'Middle & Main Mahjong'}  # rack-name prefix -> builder/logos/map.json key
def brand_of(label):
    for k in sorted(list(logos) + list(BRANDS), key=len, reverse=True):
        if label.startswith(k + ' '): return BRANDS.get(k, k), label[len(k) + 1:]
    return None, label
# Oct 18 (Tiffany): one set of mat racks per mat, on every card -> config/mat-racks-picks.json (spec 'mat_key')
MATREG = json.load(open(R + 'config/mat-racks-picks.json'))
_mk = spec.get('mat_key') if spec.get('mat_key') in MATREG else next((k for k, v in MATREG.items() if isinstance(v, dict) and spec.get('mat_file') in v.get('files', [])), None)
if _mk:
    _reg = MATREG[_mk]; spec['mat_key'] = _mk
    for _c in spec['cards']:
        _set = _c.get('set') or _c['slug'][:-(len(spec['mat_key']) + 1)]
        _c['mat_racks'] = list(_reg['racks'])
def chart_for(c):
    if 'mat_racks' not in spec and 'mat_racks' not in c: return None
    bars, other = [], []
    for l in c.get('mat_racks', spec.get('mat_racks', [])):
        if l.startswith('Bird & Bamboo '):
            n = l[len('Bird & Bamboo '):]; bars.append({'name': n, 'hex': RK.BBHEX[n], 'light': lum(RK.BBHEX[n]) > 185}); continue
        im = RK.photo(l)
        if im is None: RK.MISSING.add(l); continue
        b, n = brand_of(l)
        o = {'img': uri(im, 'PNG', maxs=700), 'name': nowood(n), 'full': nowood(l)}
        if l in TL: o['len'] = TL[l]; o['body'] = _body(im); o['ar'] = im.width / im.height
        other.append(o)
    return bars, other
TLOGO = {}
_IDX = json.load(open(R + 'assets/tiles/album/index.json'))
LOOSE_FILES = {v['file'] for v in _IDX.values() if isinstance(v, dict) and v.get('tile_mode') == 'loose'}  # Oct 17
def tlogo(b):
    if b not in TLOGO:
        f = RK.tile_logo(b); TLOGO[b] = uri(f, 'PNG', maxs=500) if f else None
    return TLOGO[b]
jobs = []; missing = {}; over = {}; PROP = {}
for c in spec['cards']:
    drawn = []
    labels = list(c['racks']) if 'mat_racks' in spec or 'mat_racks' in c else [l for l in c['racks'] if not l.startswith('Bird & Bamboo')] + [l for l in c['racks'] if l.startswith('Bird & Bamboo')] + c.get('bb', [])
    seen = set()
    for l in labels:
        if l in seen: continue
        if len(drawn) >= min(4, spec.get('max_racks', 4)): over.setdefault(c['slug'], []).append(l); continue
        seen.add(l); r = RK.by_label(l)
        if r:
            fr = 1.0 if l.startswith('Bird & Bamboo ') else RK.frac(l)  # size by the RACK; an OMM photo's pusher overhangs above it
            dd = {'img': uri(r[0], 'PNG', maxs=1400), 'label': nowood(r[1]), 'frac': fr, 'ar': r[0].width / r[0].height}
            if l in TL: dd['len'] = TL[l]; dd['body'] = _body(r[0])
            drawn.append(dd)  # card2: same angle + same length for every rack (Oct 15)
        else: missing.setdefault(c['slug'], []).append(l)
    # Nov 8 1:50pm (Playbook step 8): racks on one card must look proportional. Warn when two drawn racks differ in true
    # length by more than ~15%, or when a drawn rack has no known length (it would be drawn at the default size).
    _ls = [(d['label'], d.get('len')) for d in drawn]
    _kn = [x for x in _ls if x[1]]
    if spec.get('true_len') and len(_ls) > 1:
        if len(_kn) < len(_ls): PROP.setdefault(c['slug'], []).append('no known length: ' + ', '.join(l for l, v in _ls if not v))
        if _kn and max(v for _, v in _kn) > 1.15 * min(v for _, v in _kn): PROP.setdefault(c['slug'], []).append('lengths ' + ', '.join(f'{l} {v}in' for l, v in _kn))
    dl = {d['label'] for d in drawn}
    ch = chart_for(c); other = []
    if ch is not None: chart, other = ch
    else:
        chart = []
        for l in c.get('bb', []) + [x for x in c['racks'] if x.startswith('Bird & Bamboo')]:
            n = l[len('Bird & Bamboo '):]
            if l in dl or n in [x['name'] for x in chart] or n not in RK.BBHEX: continue
            chart.append({'name': n, 'hex': RK.BBHEX[n], 'light': lum(RK.BBHEX[n]) > 185})
    from shortname import short_title  # Nov 25 (Tiffany): long mat names shrank the title until unreadable
    from material_words import bad as _mw_bad  # Dec 10 2026 (Tiffany): never "neoprene"/"leatherette" in a title
    if _mw_bad(short_title(c['title'])): sys.exit(f"REFUSED (material_words, Tiffany Dec 10): card title {short_title(c['title'])!r} carries {_mw_bad(short_title(c['title']))}")
    if re.search(r'[\s]*[–—-]\s*$', short_title(c['title'])): sys.exit(f"REFUSED (title ends in a dash): {short_title(c['title'])!r}: set 'short' on the mat")
    # Jan 1 2027 (Tiffany, Miss Darling review): "NEVER label the MATCH CARD with "MJTI Community" or any other ... The label is for the TILE SET and the MAT NAME ONLY."
    if re.search(r"\b(MJTI|TNT|Tiles (?:&|and) Tablescapes|Facebook)\b|\bcommunity\s*[·:\-]|\b(?:rec|pick) ·", c['title'], re.I):
        sys.exit(f"REFUSED (group label on a match card, Tiffany Jan 1 2027): {c['title']!r}. The card says the tile set + the mat name only; where a rec came from is a note to her on the review page.")
    data = {'title': short_title(c['title']), 'col': c['col'], 'mat': c.get('mat') or MAT, 'tile': (uri(R + c['tile_file'], 'PNG', maxs=900) if (c.get('tile_mode') == 'loose' or c['tile_file'] in LOOSE_FILES) else uri(R + c['tile_file'], q=92, maxs=(1800 if os.environ.get('SHOT_SCALE','1')!='1' else 900))) if not c['tile_file'].startswith('data:') else c['tile_file'], 'loose': c.get('tile_mode') == 'loose' or c['tile_file'] in LOOSE_FILES,
            'racks': drawn, 'bb': chart[:3], 'mr': other[:3 if not chart else 2], 'bblogo': BBLOGO, 'navy': NAVY,
            'code': c.get('code', spec.get('code', '10% OFF  USE CODE : MAHJMATCH')), 'hol': c.get('hol', False), 'flame': c.get('flame'),
            'tlogo': tlogo(c.get('tile_brand', spec.get('tile_brand', 'Oh My Mahjong'))), 'true_len': bool(spec.get('true_len')), 'straight': c.get('straight_racks', spec.get('straight_racks'))}
    hf = f"/tmp/cards2/{c['slug']}.html"; open(hf, 'w').write(tpl.replace('__DATA__', json.dumps(data)))
    jobs.append((hf, os.path.join(out, c['file'])))
NP = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
js = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shot.js')
for i in range(0, len(jobs), 40):
    subprocess.run(['node', js] + [x for p in jobs[i:i+40] for x in p], check=True, env={'SHOT_SCALE': '2', **os.environ, 'NODE_PATH': NP}, stdout=subprocess.DEVNULL)  # Nov 23: 2x is the default (Tiffany Nov 22: sharp tile inset)
_soft = []
for _hf, _o in jobs:
    _m = _CS.measure(Image.open(_o))
    if _CS.blurry(_m) and os.path.basename(_o) not in _SOK:
        _soft.append(f'{os.path.basename(_o)} {_m}'); os.remove(_o)
if _soft: sys.exit('REFUSED (card_sharpness, Nov 9): the rendered mat is soft/pixelated; card deleted. Get a sharper photo:\n  ' + '\n  '.join(_soft))
print(len(jobs), 'cards ->', out)
try:  # Nov 22 2026 (Tiffany, Sadie Jane): mat must fill the card to its corners; no white margin, no folded corner
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'checks')); import card_mat_edge_check as _ME
    _me = _ME.run([sys.argv[1]])
    _fold = [x for x in _me if 'fold' in x]
    if _me: print('WARNING (mat photo: white margin or folded corner; LOOK and fix the box, or allow in config/card-mat-edge-ok.json):\n  ' + '\n  '.join(_me))
    if _fold: _FOLD_FAIL = 'REFUSED (Tiffany Nov 23 2026: corner repair is a rule): a folded/curled corner is on these cards. Run scripts/albumcard/corner_repair.py on the mat photo and point the spec at the repaired file:\n  ' + '\n  '.join(_fold)
except Exception as _e: print('card_mat_edge_check did not run:', _e)
if globals().get('_FOLD_FAIL'): sys.exit(_FOLD_FAIL)
if missing: print('NO REAL PHOTO (left off the card):', json.dumps(missing, ensure_ascii=False))
if over: print('OVER THE 4-RACK CAPACITY (left off the card):', json.dumps(over, ensure_ascii=False))
json.dump({'no_real_photo': missing, 'over_capacity': over} if over else missing, open(os.path.join(out, '_missing_racks.json'), 'w'), indent=1, ensure_ascii=False)
if PROP: print('WARNING (rack proportion, Playbook step 8): racks on these cards differ in length by >15% or have no known length; LOOK at the contact sheet:', json.dumps(PROP, ensure_ascii=False))
