"""THE album review page (Album Playbook, Nov 8: "The review page"). One generator for every album.

Usage: python3 scripts/albumreview/build_review.py <set> [outdir]
  outdir default: <scratchpad or /tmp>/albumreview/<set>/ . Writes:
    index.html            the page (publish this; capabilities {db: {rules: [{path: "", read: "view", write: "admin"}]}})
    files.json            {published path: source path} for the Artifact tool's `files` (cards, faces, covers, catalog)
    c/ lo/ f/ t/ cat/     images + the catalog search data (cat/catalog.json + cat/s<N>.jpg sprites)
Refuses to write anything when scripts/checks/album_gate.py <set> fails, and refuses to write index.html when
scripts/albumreview/selftest.py fails on the finished page (every ordered card shown, grid toggle, Move to #, Done never locks).

Inputs (all named by config/album-records/<set>.json): the album spec (deco_build-style JSON: groups + mats), the card
manifest (assets/cards/<set>/manifest.json, cards from gen2 = code band enforced), config/colorcards.json,
config/tnt-recs.json (TNT + other_groups), the left-out list, the faces (record faces: groups + 5 picks), the cover
options, and config/fym-mats-snapshot.json + FYM photos (scripts/albumreview/fym_images.py) for "Missed one?".

Her taps save to the artifact db, doc review/<set> (one shared doc per album):
  {set, round, v: {cardId: 'keep'|'remove'}, notes: {cardId: text}, order: {main: [...], hol: [...]}, ordering_off,
   faces: [keys], cover: index, putin: [leftoutId], adds: [{k, n, b}], anything, done, updated}
Claude reads it with ArtifactData (get review/<set>) and applies it with scripts/albumreview/read_review.py.
Cards whose spec mat carries added_after_review (added after she finished/ordered) get new:true: the page appends them after
her saved order and lists them at the top under 'New since you finished: N cards to place' with Move to #.
Page rules: X and heart only (never crush/nope/pass); mat + tiles together (match-card style); nothing pre-set she must clear."""
import json, os, re, sys, html, io, shutil
from PIL import Image
R = '/home/claude/mahjmatchmaker-data/'
sys.path.insert(0, R + 'scripts/checks'); sys.path.insert(0, R + 'scripts/albumreview')
import album_gate
import subprocess as _sp   # Dec 28 2026: the app's own top matches must have been looked at (scripts/checks/album_fym_top.py)
if not os.environ.get('SKIP_FYM_TOP'):
    _r = _sp.run([sys.executable, R + 'scripts/checks/album_fym_top.py', sys.argv[1]], capture_output=True, text=True)
    if _r.returncode and 'not in the live app' not in _r.stdout + _r.stderr: sys.exit('REFUSED (the app suggests mats this album never looked at): look at each, then add it or leave it out with a reason\n' + (_r.stdout or _r.stderr)[-3500:])
SET = sys.argv[1]
SCR = os.environ.get('CLAUDE_SCRATCH') or '/tmp/claude-0/-home-claude/05549d34-8fe3-5ca9-a6a5-308991cb9a78/scratchpad'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(SCR if os.path.isdir(SCR) else '/tmp', 'albumreview', SET)

bad, proof = album_gate.check(SET)
# [1L] (set not yet in the LIVE app) does not stop the review page: step 1 shows NOT in the live app instead, and
# album_gate keeps failing on the front door until the release ships.
FYM_PENDING = [b for b in bad if b.startswith('[1L]')]
bad = [b for b in bad if not b.startswith('[1L]')]
if FYM_PENDING: print('NOTE: ' + ' | '.join(FYM_PENDING))
if bad:
    sys.exit('REFUSED (album_gate): the review page is built only when steps 1-8 are on record:\n  ' + '\n  '.join(bad))

J = lambda p: json.load(open(R + p))
rec = J(f'config/album-records/{SET}.json')
spec = J(rec['spec']); man = J(rec['cards_dir'] + '/manifest.json')
lo_all = J(rec['leftout']['file'])[rec['leftout']['key']]
cc = J('config/colorcards.json')['sets'][SET]
snap = J('config/fym-mats-snapshot.json')
os.makedirs(OUT, exist_ok=True)
for d in ('c', 'lo', 'f', 't', 'cat', 'nf'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
FILES = {}


def put(pub, im=None, src=None, maxs=None, q=84):
    """Write an image into OUT/pub (resized jpg/png) and list it in files.json."""
    dst = os.path.join(OUT, pub)
    if im is None and maxs is None:
        shutil.copyfile(R + src, dst)
    else:
        im = im or Image.open(R + src)
        if maxs: im = im.copy(); im.thumbnail((maxs, maxs))
        if pub.endswith('.png'): im.save(dst, optimize=True)
        else: im.convert('RGB').save(dst, 'JPEG', quality=q, optimize=True, progressive=True)
    FILES[pub] = dst
    return pub


def cid(fn): return re.sub(r'-mat\.jpg$', '', fn.replace(f'{SET}-mahjong-tiles-', ''))
# Dec 1 12:19pm (Beaumont round 3 opened in her ROUND-1 order although round 2 saved a new one: "this has happened with every
# single album where I have to do the double work"). The page seeds a new round from the manifest order, so the manifest MUST
# carry her last saved order. Refuse otherwise (rebuild the cards after read_review.py has applied the order).
_last = [r for r in rec.get('rounds', []) if (r.get('answers') or {}).get('order') and not (r.get('answers') or {}).get('ordering_off')]
if _last and not os.environ.get('ORDER_OK'):
    _o = _last[-1]['answers']['order']; _want = [x for x in _o.get('main', []) + _o.get('hol', [])]
    _cards = (man if isinstance(man, list) else man.get('cards', []))
    _have = [cid(c['file']) for c in _cards]
    _w = [x for x in _want if x in _have]; _h = [x for x in _have if x in _want]
    if _w != _h:
        _i = next(i for i, (a, b) in enumerate(zip(_w, _h)) if a != b)
        sys.exit(f"REFUSED: manifest order differs from her round {_last[-1]['round']} order at #{_i+1} (hers {_w[_i]}, built {_h[_i]}). "
                 "Re-run read_review.py on that round, rebuild the cards, then build_review. (ORDER_OK=1 only if she reordered since.)")


def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and').replace("'", '')).strip('-')


# ---- cards
specmat = {m['name']: m for m in spec['mats']}
REC_GROUPS = {}
_tr = J('config/tnt-recs.json')['sets'].get(SET) or {}
def _addrec(rs, g):
    for x in rs or []:
        if isinstance(x, dict): REC_GROUPS.setdefault((slug(x.get('brand') or ''), slug(x.get('mat') or x.get('name') or '')), []).append(g)
_addrec(_tr.get('recs'), 'Tiles & Tablescapes')
for _g in (_tr.get('other_groups') or {}).get('groups', []): _addrec(_g.get('recs') or _g.get('mats'), _g['name'])
cards = []
for c in man['cards']:
    i = cid(c['file'])
    put(f'c/{i}.jpg', src=f"{rec['cards_dir']}/{c['file']}", maxs=2025, q=86)  # Nov 22 (Tiffany: tile shot soft on the cards): was maxs=1080, which shrank a 1080x1350 card to 864x1080; now the card at full size (2x cards capped at 1620 wide)
    m = specmat.get(c['mat'], {})
    tags = ['NEW, added after your review'] if m.get('added_after_review') else []
    if c.get('caption_note') == 'TNT rec': tags.append('TNT rec')
    elif c.get('caption_note') and c['caption_note'] not in ('Retired', 'Holiday match'): tags.append(c['caption_note'])
    for g_ in REC_GROUPS.get((slug(c['brand']), slug(c['mat'])), []):  # Dec 28 2026 (Tiffany): every mat recommended in a Facebook mahjong group says which group
        tags.append(f'Recommended in {g_}')
    if c.get('retired_mat'): tags.append('Retired')
    if not c.get('partner', True): tags.append('No code at this brand (caption only)')
    if c.get('lowres'): tags.append('Small brand photo')
    tags += [f'Rack note: {x}' for x in c.get('rack_notes') or []]
    tags += [f"New partner rack: {r}" for r in c.get('mat_racks', []) if r.startswith('Mahjong Register ') or r.startswith('Anders Ruff ')]
    title = f"TNT rec · {c['mat']} · {c['brand']}" if c.get('caption_note') == 'TNT rec' else c['mat']
    cards.append({'id': i, 'mat': c['mat'], 'brand': c['brand'], 'title': title, 'g': man['groups'].get(c['group'], c['group']),
                  'hol': bool(c.get('holiday')), 'why': c.get('why', ''), 'tags': tags, 'fym': c.get('fym'), 'her_note': m.get('her_note'), 'new': bool(m.get('added_after_review'))})

# ---- left out (mat full + the cards' tile inset, match-card style)
TP = rec['tile_photo']
put('t/inset.jpg', src=TP['inset'], maxs=420)
leftout = []
# Nov 23 2026 (Tiffany: 'your left out section was just enormous... half of the page'): Left out is CAPPED. Big-catalog brands
# (config/curated-brands.json) show at most 2 each, any other brand at most 3, 36 in all; her own removals always show. The full list
# stays in the leftout file (pull.py still uses it so nothing is re-suggested).
_BIG = set(J('config/curated-brands.json')['brands']); _seen = {}; _shown = []
_NEVER = {(x['brand'], x['name']) for x in J('config/album-never-show.json')['mats']}
for m in lo_all:
    if not m.get('img'): print('left-out without photo, not shown:', m['name']); continue
    if (m['brand'], m['name']) in _NEVER: continue  # 'don't ever show me Christmas Cat again'
    if m['why'].startswith('You took it out') or m['why'].startswith('Your '): _shown.append(m); continue
    if not m.get('borderline'): continue  # Dec 28 2026 (Tiffany 1:41pm): left out shows ONLY borderline calls, each with its own reason; never mats that obviously do not match
    _seen[m['brand']] = _seen.get(m['brand'], 0) + 1
    if _seen[m['brand']] <= (2 if m['brand'] in _BIG else 3) and sum(1 for x in _shown if not x['why'].startswith('You')) < 36: _shown.append(m)  # and 36 in all, plus her own removals
print(f'Left out: showing {len(_shown)} of {len(lo_all)} (capped per brand)')
lo_all = _shown
for n, m in enumerate(lo_all):
    i = f"lo-{slug(m['brand'])}-{slug(m['name'])}"
    put(f'lo/{i}.jpg', src=m['img'], maxs=900, q=82)
    leftout.append({'id': i, 'name': m['name'], 'brand': m['brand'], 'why': m['why'], 'retired': m.get('retired', False), 'hol': bool(m.get('holiday')), 'more': None})  # Nov 24 (Tiffany): never a 'More from <brand>' group
# ---- new finds (Playbook step 3b discovery): mats not in our catalog, Bring it in / Skip
disc = rec.get('discovery') or {}
finds = []
for f in disc.get('new_finds', []):
    put(f"nf/{f['id']}.jpg", src=f['img'], maxs=900, q=84)
    finds.append({k: f.get(k, '') for k in ('id', 'name', 'seller', 'url', 'source', 'why', 'note')})
    # Playbook step 10b (Nov 8): a find she brought in shows its loop status (paid link + catalog; Amazon: Associates + Ops import)
    _bi = next((b for b in rec.get('bringins', []) if b.get('id') == f['id']), None)
    if _bi:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bringins as _BI
        finds[-1]['bi'] = _BI.status(_bi) + f" · {_bi.get('route')}"; finds[-1]['biDone'] = not _BI.missing(_bi)

# ---- tiles, covers, colour card, wheel, faces
put('t/tile.jpg', src=TP['file'], maxs=1400)
put('t/cc.jpg', src=rec['colorcard_img'], maxs=1400)
# Dec 10 2026 (Tiffany, Goat round 1): the large colour-WHEEL card is RETIRED; the review page shows the colour card only.
# (the dating-profile carousel carries its own colour-wheel graphic later). wheel_img is no longer required or published.
covers = []
for n, o in enumerate(rec['covers']['options']):
    put(f't/cover-{n}.jpg', src=o['img'], maxs=1080)
    covers.append({'n': n, 'label': o['label'], 'note': o.get('note', '')})
fz = rec['faces']; picks = [p['key'] if isinstance(p, dict) else p for p in fz['picks']]
whys = {p['key']: p.get('why', '') for p in fz['picks'] if isinstance(p, dict)}
fgroups = []
for g in fz['groups']:
    for it in g['items']: put(f"f/{it['key']}.png", src=fz['dir'] + it['key'] + '.png', maxs=240)
    fgroups.append({'title': g['title'], 'items': [{'k': it['key'], 'l': it['label'], 'why': whys.get(it['key'], '')} for it in g['items']]})

# ---- catalog for "Missed one?": every visible FYM mat, 96px thumbs packed in sprites of 400
from fym_images import image_bytes
vis = [(k, m) for k, m in snap['mats'].items() if not m.get('hid')]
vis.sort(key=lambda x: (x[1]['bn'].lower(), x[1]['n'].lower()))
CACHE = os.path.join(SCR if os.path.isdir(SCR) else '/tmp', 'albumreview', '_fymthumbs')
os.makedirs(CACHE, exist_ok=True)
need = [m['f'] for k, m in vis if not os.path.exists(os.path.join(CACHE, m['f'].replace('/', '_') + '.jpg'))]
if need:
    for f, b in image_bytes(need).items():
        try:
            im = Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((96, 96))
            sq = Image.new('RGB', (96, 96), (246, 238, 230)); sq.paste(im, ((96 - im.width) // 2, (96 - im.height) // 2))
            sq.save(os.path.join(CACHE, f.replace('/', '_') + '.jpg'), quality=80)
        except Exception: pass
in_album = {c['mat'] + '|' + c['brand'] for c in cards}
cat, per, T = [], 400, 96
sheets = [Image.new('RGB', (20 * T, 20 * T), (246, 238, 230)) for _ in range((len(vis) + per - 1) // per)]
for n, (k, m) in enumerate(vis):
    p = os.path.join(CACHE, m['f'].replace('/', '_') + '.jpg')
    s, j = divmod(n, per)
    if os.path.exists(p): sheets[s].paste(Image.open(p), ((j % 20) * T, (j // 20) * T))
    cat.append([k, m['n'], m['bn'], s, j, 1 if m.get('hol') else 0, 1 if (m['n'] + '|' + m['bn']) in in_album else 0])
for s, im in enumerate(sheets):
    im.save(os.path.join(OUT, f'cat/s{s}.jpg'), quality=72, optimize=True, progressive=True); FILES[f'cat/s{s}.jpg'] = os.path.join(OUT, f'cat/s{s}.jpg')
json.dump(cat, open(os.path.join(OUT, 'cat/catalog.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
FILES['cat/catalog.json'] = os.path.join(OUT, 'cat/catalog.json')

# ---- proof for "What Claude did" (steps 1-8), all read from data via album_gate
P = proof; t = P['research']['tnt'] or {}; og = P['research']['other'] or {}
tnt_recs = len(t.get('recs', [])); og_recs = len(og.get('recs', []))
groups_txt = 'Tiles & Tablescapes' + ''.join(f", {g['name']} ({g['members']})" for g in og.get('groups', []))
terms = ', '.join(f'“{x}”' for x in og.get('terms', [])) or '—'
pool = P['pool']
ck = P.get('catalog') or {}
import datetime as _dt
CKT = _dt.datetime.fromisoformat(ck['at']).strftime('%b %-d, %-I:%M %p').replace('AM', 'am').replace('PM', 'pm') if ck.get('at') else ''
nhol = sum(1 for c in cards if c['hol'])
# Dec 10 2026 (Tiffany 11:38am: 'the tiles are not there. AND I was told this item was DONE on my review page'): step 1 reads the LIVE app
# (scripts/checks/fym_live.py), never the config mapping alone.
import fym_live as _FL
_FYML = _FL.live(True) or {}
_FYM_LIVE = bool(P['fym'].get('slug') and P['fym'].get('slug') in (_FYML.get('sets') or []))
steps = [
 {'n': 1, 'name': 'Tiles ready in Find Your Mat-ch', 'ok': bool(_FYM_LIVE),
  'txt': (f"Your tile photo yes: {TP['approved_at'][:16].replace('T', ' ')}. " if TP.get('approved_at') else '')
         + (f"In the LIVE app (Find Your Mat-ch {_FYML.get('version')}, read {_FYML.get('read_at', '')[:16].replace('T', ' ')} UTC): tile photo, colours and Table view walls ({P['fym'].get('back')})." if _FYM_LIVE
            else f"NOT in the live Find Your Mat-ch yet (read {(_FYML or {}).get('read_at', 'never')[:16].replace('T', ' ')} UTC, version {(_FYML or {}).get('version', '?')}). The set is prepared in config only; this turns done when the live app has it.")
         + " The tile shot on the cards is under The tiles.", 'img': 't/tile.jpg'},
 {'n': 2, 'name': 'Colour card', 'ok': bool(P['colorcard'].get('img')), 'txt': 'Back colour first, then layers, then face colours by how many tiles carry them.', 'img': 't/cc.jpg'},
 {'n': 3, 'name': 'Facebook research', 'ok': bool(t.get('scanned') and og.get('scanned')),
  'txt': f"Searched {groups_txt}. Terms: {terms}. Tiles & Tablescapes recs: {tnt_recs}; other groups: {og_recs}. " + (og.get('note') or '')},
 {'n': '3b', 'name': 'Mat discovery', 'ok': bool(disc.get('at')),
  'txt': f"{len(disc.get('searches', []))} searches (" + ', '.join(sorted({x['where'] for x in disc.get('searches', [])})) + '): ' + '; '.join(f"“{x['terms']}”" for x in disc.get('searches', [])) + f". New finds: {len(disc.get('new_finds', []))} (below, Bring it in or Skip). Missed catalog mats added: " + ((disc.get('misses_added') if isinstance(disc.get('misses_added'), str) else ', '.join(disc.get('misses_added') or [])) or 'none') + '. ' + (('Complementary side: ' + '; '.join(f"“{x['terms']}”" for x in disc.get('searches', []) if x.get('complementary')) + '. ' + disc.get('complementary', '') + ' ') if disc.get('complementary') else '') + disc.get('recheck_nonpartner', '')},
 {'n': 4, 'name': 'Candidates pulled', 'ok': bool(pool.get('size') and ck.get('at')),
  'txt': (f"Catalog checked {CKT}: {len(ck.get('added', []))} new mats added ({ck.get('shopmy_new', 0)} from ShopMy, {ck.get('partner_new', 0)} from partner stores). " if ck.get('at') else 'Catalog not checked. ')
         + f"Pool of {pool.get('size')} mats ({pool.get('year_round', '?')} year-round, {pool.get('holiday', '?')} holiday in Find Your Mat-ch, plus the new ones). Sources: " + '; '.join(pool.get('sources', [])) + '.'},
 {'n': 5, 'name': 'By-sight check', 'ok': P['leftout'] > 0, 'txt': f"{P['leftout']} mats cut by eye. Each one is in Left out below with the reason. " + (rec.get('bysight') or {}).get('catalog_new', '')},
 {'n': 6, 'name': 'Holiday section', 'ok': bool(P['holiday']['n'] or P['holiday'].get('note')),
  'txt': f"{nhol} holiday cards. " + (P['holiday'].get('note') or '')},
 {'n': 7, 'name': 'Ordered', 'ok': True,
  'txt': 'Standouts first: the 5-6 matches that look best together (the colour card top 3 come from them). Colour theory carries the weight; your past pairings and Tiles & Tablescapes recs add a little (' + str(P['cards'].get('tnt', 0)) + ' TNT recs, labelled, no automatic front spot). ' + (rec.get('rank') or {}).get('note', '')},
 {'n': 8, 'name': 'Cards built', 'ok': P['cards'].get('band') == 'PASS',
  'txt': f"{P['cards'].get('n')} match cards. Code band check: {P['cards'].get('band')} (every card with a partner piece says MAHJMATCH)."},
]
rounds = rec.get('rounds', [])
# ROUND NUMBER = last APPLIED round + 1 (Tiffany Nov 17 1:35am: her X's and Move-to numbers vanished). A republish that only adds
# cards/fixes photos must keep the SAME round, or the page treats her saved answers as an old round and starts her over (and the
# next save overwrites them). Only read_review.py (which applies her answers) moves the round forward.
_applied = [r.get('round', 0) for r in rounds if r.get('applied_at')]
ROUND = (max(_applied) + 1) if _applied else 1
DATA = {'set': SET, 'name': rec['name'], 'brand': rec['brand'], 'round': ROUND,
        'last': rounds[-1] if rounds else None, 'steps': steps, 'covers': covers, 'coverDefault': rec['covers'].get('default', 0),
        'finds': finds, 'faces': fgroups, 'picks': picks, 'legacyFaces': rec.get('legacy_faces_key'), 'cards': cards, 'leftout': leftout,
        'groupsOrder': list(dict.fromkeys(c['g'] for c in cards if not c['hol']))}

# ---- social drafts (ALBUM-STEPS B6, Dec 10 2026): record 'social_drafts' {lede, items:[{k,title,why,imgs[],video,poster,text_file,tall}]}
# -> copied under s/ and shown at the top of the page; her "Looks good" + notes save to review/<set>.social.
SOC = rec.get('social_drafts') or {}
soc_items = []
os.makedirs(os.path.join(OUT, 's'), exist_ok=True)
for it in SOC.get('items', []):
    x = {'k': it['k'], 'title': it['title'], 'why': it.get('why', ''), 'tall': bool(it.get('tall'))}
    x['imgs'] = [put(f"s/{it['k']}-{i}.jpg", src=src_, maxs=1350, q=86) for i, src_ in enumerate(it.get('imgs', []))]
    if it.get('video'):
        pub = f"s/{it['k']}.mp4"; shutil.copyfile(R + it['video'], os.path.join(OUT, pub)); FILES[pub] = os.path.join(OUT, pub); x['video'] = pub
    if it.get('poster'): x['poster'] = put(f"s/{it['k']}-poster.jpg", src=it['poster'], maxs=1080)
    for j, v in enumerate(it.get('videos', [])):   # Dec 10 2026: two versions side by side (e.g. two colourways of one story) under one approval
        pub = f"s/{it['k']}-v{j}.mp4"; shutil.copyfile(R + v['src'], os.path.join(OUT, pub)); FILES[pub] = os.path.join(OUT, pub)
        x.setdefault('videos', []).append({'src': pub, 'poster': put(f"s/{it['k']}-v{j}-poster.jpg", src=v['poster'], maxs=1080) if v.get('poster') else '', 'label': v.get('label', '')})
    if it.get('text_file'): x['text'] = open(R + it['text_file']).read()
    soc_items.append(x)
DATA['social'] = soc_items; DATA['socialLede'] = SOC.get('lede', '')
e = html.escape
TPL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'review_template.html')).read()
page = (TPL.replace('__TITLE__', e(f"{rec['name']} Album Review"))
           .replace('__SETNAME__', e(rec['name'])).replace('__BRAND__', e(rec['brand']))
           .replace('__COL__', cc.get('col', '#7a2c55'))
           .replace('"__DATA__"', json.dumps(DATA, ensure_ascii=False).replace('</', '<\\/')))
# Self-test BEFORE the page is written (Nov 8 3:06pm: Scarlett vanished, grid looked gone, Done must not lock):
# a saved order with NEW cards placed near the top must render every card, in order, in cards + grid view; Move to # works
# on every NEW card; controls stay live after Done; no console errors. REVIEW_SELFTEST_DOC=<her saved doc json> also tests hers.
import selftest
TMP = os.path.join(OUT, '_selftest.html'); open(TMP, 'w').write(page)
try:
    fails = selftest.run(TMP)
    if os.environ.get('REVIEW_SELFTEST_DOC'): fails += ['(her saved doc) ' + x for x in selftest.run(TMP, json.load(open(os.environ['REVIEW_SELFTEST_DOC'])))]
finally:
    os.remove(TMP)
if fails:
    sys.exit('REFUSED (review page self-test):\n  ' + '\n  '.join(fails))
print('review page self-test: PASS')
if not any(c.get('holiday') for c in json.load(open(R + rec['cards_dir'] + '/manifest.json'))['cards']):  # Dec 28 2026: no empty Holiday tab
    page = page.replace('<a href="#holiday">Holiday</a>', '').replace('<h2 id="holiday">Holiday matches</h2>', '<h2 id="holiday" hidden>Holiday matches</h2>')
    page = page.replace('<p class="lede">Christmas, Hanukkah and winter-snow mats. Same controls.</p>\n  <div class="bar2">', '<div class="bar2" style="display:none">').replace('<div class="list" id="hol">', '<div class="list" id="hol" style="display:none">')
open(os.path.join(OUT, 'index.html'), 'w').write(page)
json.dump(FILES, open(os.path.join(OUT, 'files.json'), 'w'), indent=0)
print(f'ALBUM REVIEW PAGE {SET}: {OUT}/index.html  ({len(cards)} cards, {len(leftout)} left out, {len(cat)} catalog mats, {len(FILES)} files)')

# Tiffany Nov 21 2026 11:38pm ('Make it a rule, please. This drives me crazy... it's what draws out this process, is doing the double work'):
# a republish while she is inside a review page reloads it and loses what she had not saved. Printed last on every build so no
# session can miss it.
print('''
STOP BEFORE YOU PUBLISH THIS PAGE (CLAUDE.md, ALBUMS rule 5):
  1. ArtifactData get review/<set> on the review artifact.
  2. If `done` is false and `updated` is less than 2 hours old, she is in the page: DO NOT PUBLISH. Not the page, not one card image.
  3. Queue the fix (docs/OVERDUE.md) and apply it after she taps Done.

SAME RUN, RIGHT AFTER YOU PUBLISH (Tiffany Dec 10: "Year of the Goat round 2 never showed on my HQ Albums tab"):
  4. Record the send: review.url + review.sent (round 1) or review.round<N>_sent in config/album-records/<set>.json.
  5. Put it on HQ Albums: python3 scripts/albumreview/hq_albums.py plan <set>  (row + item to write to hq/albums),
     then python3 scripts/albumreview/hq_albums.py mark <set> --version <hq/albums version>. album_gate [10g] FAILS until both are done.
''')
