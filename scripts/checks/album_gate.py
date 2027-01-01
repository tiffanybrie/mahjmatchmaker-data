"""album_gate (Album Playbook, Nov 8: "How it's enforced" -> "Every step, start to finish").

An album's review page may only be built once its record shows steps 1-8 done. The record is
config/album-records/<set>.json (see that file's _about); the other inputs are the shared configs.

Checks, in playbook order:
  [1] FYM set ready     config/album-fym-sets.json colorcards.<set> -> an FYM slug, and that slug has walls
                        (a back colour in config/tableview-back-colors.json)
  [2] colour card       config/colorcards.json sets.<set> with backs + faces, and the colour card image exists
  [3] TNT search        config/tnt-recs.json sets.<set> with scanned + source + posts_read > 0 + terms[] + scrolled_to_end (tnt_check.py)
  [3b] other groups     config/tnt-recs.json sets.<set>.other_groups: scanned + groups[] (each with members),
                        or an empty groups list WITH a note
  [0] tile photo        record tile_photo approved_at set (her yes in chat; scripts/checks/tile_photo_check.py)
  [3c] mat discovery   record discovery {at, searches[]} (light Google/Etsy/Amazon search; finds may be empty) + variety warning
  [4] pool              record pool.size > 0 and pool.sources
  [4b] committed pull   record pool.pulled_by = scripts/albumreview/pull.py and pool.no_photo = 0
  [4a] catalog fresh    record catalog_checked.at the same day as pool.pulled_at and not after it
                        (scripts/albumreview/catalog_refresh.py: ShopMy every collection + partner-store sweep)
  [5] by-sight pass     the left-out list exists, has mats, and every mat has a reason
  [6] holiday           the album spec has holiday cards, or record holiday.considered + note (none fit)
  [7] faces pre-picked  record faces.picks = 5 keys, each with a face image
  [8] cards + code band manifest exists, every card file exists, card_code_band_check passes on it
  [8b] card sharpness   no card has a blurry/pixelated mat (card_sharpness.py; Nov 9)
  [1L] FYM live      the album's FYM set + record fym_mats are in the LIVE build (fym_live_check.py; Tiffany Dec 10)
  [8m] material words   no 'neoprene'/'leatherette' in a MATCH CARD TITLE (material_words.py; Tiffany Dec 10; captions may name them)

Usage:
  python3 scripts/checks/album_gate.py <set>        PASS / FAIL with the missing steps (exit 1 on FAIL)
  python3 scripts/checks/album_gate.py --in-progress   every album in progress (front door; reads docs/status/live-albums.json)
  python3 scripts/checks/album_gate.py --refresh-live  re-check which colour-card albums are live (network)
  python3 scripts/checks/album_gate.py <set> --golive   GO-LIVE mode (Playbook step 10b, Nov 8 6:02pm): steps 1-8 PLUS
                        [10b] every bring-in in record "bringins" has its paid link (route from config/link-routes.json:
                        ShopMy link for shopmy-*; Amazon also saved in Associates + imported by Ops) AND catalog staging
                        (scripts/albumreview/bringins.py missing()). Run before the album goes live (NEW-ALBUM-CHECKLIST).
Imported by scripts/albumreview/build_review.py (refuses to write the page on FAIL) and scripts/hooks/front_door.py."""
import json, os, os, sys, glob
R = '/home/claude/mahjmatchmaker-data/'
sys.path.insert(0, R + 'scripts/checks')
from tnt_check import complete as _tnt_complete, why_incomplete as _tnt_why
sys.path.insert(0, R + 'scripts/checks')


def J(p, default=None):
    try: return json.load(open(R + p))
    except Exception: return default


def record(s):
    return J(f'config/album-records/{s}.json')


def variety(s, rec):
    import glob as _g
    tops = {}
    for f in _g.glob(R + 'scripts/albumcard/specs/*.json'):
        try: d = json.load(open(f))
        except Exception: continue
        if not isinstance(d, dict) or not isinstance(d.get('mats'), list): continue
        key = os.path.basename(f).rsplit('_', 1)[0]
        tops[key] = [m.get('name') for m in d['mats'] if isinstance(m, dict) and not m.get('holiday')][:6]
    mine = tops.get(os.path.basename(rec.get('spec', '')).rsplit('_', 1)[0], [])
    if not mine: return None
    common = [n for n in mine if sum(1 for k, v in tops.items() if n in v and k != os.path.basename(rec['spec']).rsplit('_', 1)[0]) >= 5]
    return f'all 6 standouts are in the top 6 of 5+ other albums ({", ".join(common)}): add one rare or special match' if len(common) == len(mine) == 6 else None


def check(s):
    """Returns (problems, proof). proof = what the review page shows for steps 1-8."""
    bad, proof = [], {}
    rec = record(s)
    if rec is None:
        return [f'[0] no album record config/album-records/{s}.json'], proof
    # [0t] Tiffany Dec 5 2026 11:04pm (Mahj Pit Merry Merry cancelled after a review page was built): "they are TRAVEL tiles and we
    # don't match travel tiles to full size mats." A travel / mini set never gets an album; a cancelled record never comes back.
    if rec.get('status', '').upper().startswith('CANCELLED'):
        return [f"[0t] {s} is CANCELLED by Tiffany ({rec.get('cancelled','')}): never rebuild, re-surface or publish it"], proof
    import re as _re
    if _re.search(r'(?i)\btravel[- ]?size|\btravel (tiles?|set)|\bmini (tiles?|set)', ' '.join(str(rec.get(k, '')) for k in ('_about', 'name', 'spec', 'notes'))) and not rec.get('travel_ok_by_tiffany'):
        bad.append(f"[0t] {s} reads as a TRAVEL / mini tile set: no album for travel tiles on full-size mats (her rule Dec 5). Stop before any work.")
    # [0] tile photo approved by her in chat (Playbook step 0, Nov 8 1:37pm)
    from tile_photo_check import problem as tp_problem, tile_photo
    tpp = tp_problem(s)
    if tpp: bad.append('[0] ' + tpp)
    tp = tile_photo(s) or {}
    proof['tile_photo'] = tp
    # [1] FYM set + walls
    afs = J('config/album-fym-sets.json', {})
    slug = (afs.get('colorcards') or {}).get(s)
    walls = J('config/tableview-back-colors.json', {})
    w = walls.get(slug) if slug else None
    if not slug: bad.append(f'[1] tiles not set up in Find Your Mat-ch: config/album-fym-sets.json colorcards.{s} has no FYM set')
    elif not (isinstance(w, dict) and w.get('back')): bad.append(f'[1] FYM set {slug} has no walls (config/tableview-back-colors.json)')
    # [1L] Tiffany Dec 10 11:38am: Goat's review page said "in Find Your Mat-ch" from these config entries while the live
    # app had no Goat set. In the app = in the LIVE build (site-app/live.json), read by scripts/checks/fym_live_check.py.
    import fym_live_check as _FLC
    _fl = _FLC.problems(s)
    bad += _fl
    proof['fym'] = {'slug': slug, 'back': (w or {}).get('back'), 'photo': tp.get('file'), 'live': not _fl,
                    'live_version': (_FLC._mem.get('v') or {}).get('version'), 'live_problems': _fl}
    for k in ('file', 'inset'):
        if tp.get(k) and not os.path.exists(R + tp[k]): bad.append(f"[1] tile photo file missing: {tp[k]}")
    # [2] colour card
    cc = (J('config/colorcards.json', {}).get('sets') or {}).get(s)
    if not cc or not cc.get('backs') or not cc.get('faces'): bad.append(f'[2] no colour card in config/colorcards.json sets.{s}')
    img = rec.get('colorcard_img')
    if not img or not os.path.exists(R + img): bad.append(f'[2] colour card image missing ({img})')
    proof['colorcard'] = {'img': img, 'wheel': rec.get('wheel_img'), 'backs': (cc or {}).get('backs'), 'faces': (cc or {}).get('faces')}
    # [3] TNT + [3b] other groups
    # Nov 21 2026 (Tiffany 6:35pm, Sadie Jane): she may tell Claude to build the album WITHOUT the Facebook research and add it
    # after (record research_deferred {by: 'Tiffany', at, words}). Then [3] [3b] [3c] [4a] do not block; they stay owed (OVERDUE).
    _defer = isinstance(rec.get('research_deferred'), dict) and rec['research_deferred'].get('by') == 'Tiffany' and rec['research_deferred'].get('words')
    _n3 = len(bad)
    t = (J('config/tnt-recs.json', {}).get('sets') or {}).get(s)
    if not (isinstance(t, dict) and t.get('scanned') and t.get('source')): bad.append(f'[3] no Tiles & Tablescapes search on record (config/tnt-recs.json sets.{s})')
    elif not _tnt_complete(t): bad.append(f'[3] Tiles & Tablescapes search not proven exhaustive ({_tnt_why(t)}): config/tnt-recs.json sets.{s} needs posts_read > 0, terms[], scrolled_to_end: true (Tiffany Nov 8 6:20pm)')
    og = (t or {}).get('other_groups')
    if not isinstance(og, dict) or not og.get('scanned'): bad.append(f'[3b] other big Facebook groups not searched (config/tnt-recs.json sets.{s}.other_groups)')
    elif not og.get('groups') and not og.get('note'): bad.append('[3b] other_groups has no groups and no note saying why')
    elif any(not g.get('members') for g in og.get('groups', [])): bad.append('[3b] other_groups: every group needs its member count')
    proof['research'] = {'tnt': t, 'other': og}
    # [3c] mat discovery (Playbook step 3b, Tiffany Nov 8 1:59pm): a light targeted web search on record (finds may be empty)
    dsc = rec.get('discovery') or {}
    if not dsc.get('at') or not dsc.get('searches'): bad.append(f'[3c] no mat discovery on record (record discovery {{at, searches, new_finds, misses_added}})')
    if _defer: proof['research_deferred'] = {'record': rec['research_deferred'], 'owed': bad[_n3:]}; del bad[_n3:]
    # variety (warning only): the top 6 should not all be mats already in the top 6 of 5+ other albums
    proof['variety_warning'] = variety(s, rec)
    # [4] pool
    pool = rec.get('pool') or {}
    if not pool.get('size') or not pool.get('sources'): bad.append('[4] no candidate pool on record (record pool.size + sources)')
    proof['pool'] = pool
    # [4b] the pull is the committed one (Nov 8, after Tiffany caught Britt Mills Scarlett + Flora missing from Deco Lagoon: the
    # scratch pull silently dropped 13 scored mats with no gallery photo and never showed the contrast side)
    if pool and (pool.get('pulled_by') != 'scripts/albumreview/pull.py' or pool.get('no_photo', 1) != 0):
        bad.append(f'[4b] pool not pulled by scripts/albumreview/pull.py (every FYM photo, no silent drops, contrast side on the sheets): run python3 scripts/albumreview/pull.py {s} <out> --record and judge its miss sheets')
    # [4a] catalog up to date before the pull (Tiffany Nov 8 1:33pm): catalog_checked the same day as pool.pulled_at, not after it
    ck = rec.get('catalog_checked') or {}
    import datetime as _dt
    try:
        ca, pa = _dt.datetime.fromisoformat(ck['at']), _dt.datetime.fromisoformat(pool['pulled_at'])
        if ca.date() != pa.date(): bad.append(f"[4a] catalog checked {ca:%b %d} but the pool was pulled {pa:%b %d}: run scripts/albumreview/catalog_refresh.py {s} the day of the pull")
        elif ca > pa: bad.append('[4a] the pool was pulled before the catalog check: re-pull after scripts/albumreview/catalog_refresh.py')
    except Exception:
        bad.append(f'[4a] catalog not checked before the pull (record catalog_checked + pool.pulled_at): run scripts/albumreview/catalog_refresh.py {s}')
    proof['catalog'] = ck
    # [5] by-sight
    lo = rec.get('leftout') or {}
    lst = (J(lo.get('file', ''), {}) or {}).get(lo.get('key')) if lo.get('file') else None
    if not lst: bad.append('[5] no by-sight pass: the left-out list is missing or empty')
    elif any(not (m.get('why') or '').strip() for m in lst): bad.append('[5] left-out mats without a reason: ' + ', '.join(m['name'] for m in lst if not (m.get('why') or '').strip()))
    proof['leftout'] = len(lst or [])
    # [6] holiday
    spec = J(rec.get('spec', ''), {}) or {}
    # [5b] big catalogs (Tiffany Nov 7-8; broken on Sadie Jane Nov 21 with 8 Let's Be Besties + 2 unpicked Bougie): only the best few
    # in the album, the rest in the left-out list with more_from; Bougie only from her own picks (record her_picks_ok: [names]).
    _bc = J('config/album-big-catalogs.json', {}) or {}
    _max, _ok = _bc.get('max_per_album', 4), set(rec.get('her_picks_ok') or [])
    for _b in _bc.get('brands', ["Let's Be Besties", 'YOLO Mahjong', 'Bougie Mahjong']):
        _mx = (_bc.get('max_by_brand') or {}).get(_b, _max)
        _n = [m['name'] for m in spec.get('mats', []) if m.get('brand') == _b and m.get('group') != 'holiday' and not m.get('holiday') and m['name'] not in _ok]
        if len(_n) > _mx: bad.append(f"[5b] {len(_n)} {_b} mats in the album (max {_mx}; her picks in record her_picks_ok don't count): take the weakest out (no 'More from' section, Tiffany Nov 24): " + ', '.join(_n))
    _bg = [m['name'] for m in spec.get('mats', []) if m.get('brand') in _bc.get('her_picks_only', ['Bougie Mahjong']) and m['name'] not in _ok]
    if _bg: bad.append('[5b] Bougie Mahjong only through her picks; not on record her_picks_ok: ' + ', '.join(_bg))
    nh = sum(1 for m in spec.get('mats', []) if m.get('holiday'))
    hol = rec.get('holiday') or {}
    if not nh and not (hol.get('considered') and hol.get('note')): bad.append('[6] no holiday section and no record that holiday mats were considered')
    proof['holiday'] = {'n': nh, 'note': hol.get('note')}
    # [7] faces
    fz = rec.get('faces') or {}
    picks = [p['key'] if isinstance(p, dict) else p for p in fz.get('picks', [])]
    # 5 = Claude's pre-picks; her own picks on the review page are final at any count >= 5 (A YES IS A YES; Deco Lagoon: 7, Nov 8)
    # Jan 1 2027 (Sunday Blues): she kept 4 of the 5; her own count is final at any number, the 5 is only for Claude's pre-picks
    if len(picks) < (1 if fz.get('her') else 5): bad.append(f'[7] faces not pre-picked: need 5, record has {len(picks)}')
    miss = [k for k in picks if not os.path.exists(R + fz.get('dir', '') + k + '.png')]
    if miss: bad.append('[7] face images missing: ' + ', '.join(miss))
    proof['faces'] = picks
    # [8] cards + code band
    cd = rec.get('cards_dir')
    man = J(f'{cd}/manifest.json') if cd else None
    if not man or not man.get('cards'): bad.append(f'[8] no match cards (manifest {cd}/manifest.json)')
    else:
        gone = [c['file'] for c in man['cards'] if not os.path.exists(f'{R}{cd}/{c["file"]}')]
        if gone: bad.append(f'[8] {len(gone)} card image(s) missing, e.g. {gone[0]}')
        from card_code_band_check import check_file
        band = check_file(R + f'{cd}/manifest.json')
        if band: bad.append(f'[8] code band check FAIL: {band[0]}')
        names = {m['name'] for m in spec.get('mats', [])}
        notin = [c['mat'] for c in man['cards'] if c['mat'] not in names]
        if notin: bad.append(f'[8] cards are stale (not in the spec): {", ".join(notin[:3])}; rebuild the cards')
        nspec = [m['name'] for m in spec.get('mats', []) if m['name'] not in {c['mat'] for c in man['cards']}]
        if nspec: bad.append(f'[8] spec mats with no card: {", ".join(nspec[:3])}; rebuild the cards')
        # [8b] Nov 9 (Tiffany: blurry Dec 1994 + Festive Plaid card, white-boxed Virora tiles): every built card's mat must be sharp
        # and its tile inset filled (card_sharpness / tile_fill_check; gen2.py refuses new ones, this catches older builds)
        import card_sharpness as _CS
        from PIL import Image as _I
        _ok = _CS.ok_list(); _soft = []
        for c in man['cards']:
            f = f'{R}{cd}/{c["file"]}'
            if os.path.exists(f) and c['file'] not in _ok and _CS.blurry(_CS.measure(_I.open(f))): _soft.append(c['file'])
        if _soft: bad.append(f'[8b] {len(_soft)} card(s) with a blurry/pixelated mat, e.g. {_soft[0]}: re-render from the brand full-size photo')
        proof['cards'] = {'n': len(man['cards']), 'tnt': sum(1 for c in man['cards'] if c.get('caption_note') == 'TNT rec'), 'band': 'PASS' if not band else 'FAIL'}
    try:  # [8m] Tiffany Dec 10 2026: never "neoprene"/"leatherette" in a MATCH CARD TITLE (captions/pages may name them, her 2:30pm correction)
        import material_words as _MW
        _mw = _MW.check_album(s)
        if _mw: bad.append(f'[8m] "neoprene"/"leatherette" in a match card title ({len(_mw)}), e.g. {_mw[0]}: scrub it (scripts/checks/material_words.py)')
    except Exception as _e: bad.append(f'[8m] material_words check did not run: {_e}')
    return bad, proof


SKIP = {'style-of-your-life'}  # dropped Nov 7 11:47pm (Dillard's exclusive), same as tnt_check


def refresh_live():
    """Writes docs/status/live-albums.json: colour-card sets whose album page answers 200 (profile 'album' URL, else
    /<set>-mahjong-tile-matches). Network; the morning HQ cleanup / any chat runs it. The front door only reads the file."""
    import subprocess, datetime
    cc = J('config/colorcards.json', {}).get('sets', {})
    live = []
    for s in cc:
        u = (J(f'config/profiles/{s}.json', {}) or {}).get('album') or f'https://www.mahjmatchmaker.com/{s}-mahjong-tile-matches'
        c = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-L', '--max-time', '10', u], capture_output=True, text=True).stdout
        if c == '200': live.append(s)
    os.makedirs(R + 'docs/status', exist_ok=True)
    json.dump({'at': datetime.datetime.now().isoformat(timespec='seconds'), 'live': live}, open(R + 'docs/status/live-albums.json', 'w'), indent=1)
    return live


def in_progress():
    """Albums in progress = config/album-fym-sets.json 'upcoming' sets that have a colour card, plus every colour-card set
    with an FYM set whose album is not live (record live:true or docs/status/live-albums.json)."""
    afs = J('config/album-fym-sets.json', {})
    cc = J('config/colorcards.json', {}).get('sets', {})
    fym = afs.get('colorcards') or {}
    slug2set = {v: k for k, v in fym.items() if v}
    live = set(J('docs/status/live-albums.json', {}).get('live', []))
    out = {slug2set[x] for x in (afs.get('upcoming') or {}) if x in slug2set}
    for s in cc:
        if s in SKIP or s in live or not fym.get(s) or (record(s) or {}).get('live'): continue
        out.add(s)
    return sorted(out - SKIP)


def slot_check(s):
    """[10c] ONE ALBUM A WEEK (Tiffany Nov 10): a go-live date in config/album-launch-slots.json,
    not before it, and no other album in the same Mon-Sun week."""
    import datetime as dt
    sl = J('config/album-launch-slots.json', {}).get('slots', {})
    slug = s.lower().replace(' ', '-').replace('(', '').replace(')', '')
    keys = [k for k in sl if k == slug or k == s]
    if not keys:
        return [f"[10c] {s}: no go-live slot. Pick its week in config/album-launch-slots.json (one album a week; stage it hidden until then)"]
    d = dt.date.fromisoformat(sl[keys[0]]); bad = []
    if dt.date.today() < d: bad.append(f"[10c] {s}: slot is {d}, not yet. Keep the page hidden until then")
    wk = d.isocalendar()[:2]
    # Nov 26 (Tiffany, 2:08am): one album a week is a goal, not a rule. A week listed in overrides is waived for the albums named there.
    waived = any(dt.date.fromisoformat(w).isocalendar()[:2] == wk for w in J('config/album-launch-slots.json', {}).get('overrides', {}))
    others = [] if waived else [k for k, v in sl.items() if k != keys[0] and dt.date.fromisoformat(v).isocalendar()[:2] == wk]
    if others: bad.append(f"[10c] {s}: week of {d} already has {', '.join(others)}. One album a week: move it")
    return bad


def golive(s):
    """[10b] bring-in loop: every bring-in closed (paid link + catalog staging)."""
    sys.path.insert(0, R + 'scripts/albumreview')
    import bringins as BI
    bad = []
    # [10f] Dec 5 2026 (Tiffany 10:28pm: "how did Beaumont go live without the carousel/stories/reel?"): the kit was in the
    # checklist but nothing refused go-live without it. assets/social/<set>-launch/ must hold caption, carousel, story, reel cover.
    _kn = s.replace('_', '-')
    _kd = R + f'assets/social/{_kn}-launch/'
    _have = os.listdir(_kd) if os.path.isdir(_kd) else []
    for _need, _pat in (('caption', 'ig-caption.txt'), ('carousel', 'carousel'), ('story', 'story'), ('reel cover', 'cover')):
        if not any(_pat in f for f in _have):
            bad.append(f"[10f] launch kit missing {_need} in assets/social/{_kn}-launch/ (carousel + every-slide stories + reel with cover are built BEFORE go-live)")
    for e in (record(s) or {}).get('bringins', []):
        m = BI.missing(e)
        if m: bad.append(f"[10b] bring-in {e.get('mat')} ({e.get('brand')}, route {e.get('route')}) still needs: " + ', '.join(m))
    # [10e] Tiffany Dec 3 11:46am (Beaumont went live with the retired colour-wheel graphic and no profile cards:
    # "we're no longer supposed to use the where her colors sit on the color wheel... those profile cards are
    # supposed to be run through me for approval"). The page block must carry NO colour wheel, and the album's
    # profile text must be approved by her (config/profiles/<set>.json "approved_by_tiffany") before go-live.
    import glob as _g
    for f in _g.glob(R + f'site/livepatch/{s}-album-*/*codeblock*.html'):
        h = open(f, encoding='utf-8').read()
        if 'mm3-wheel' in h or 'color-wheel' in h or 'colors on the wheel' in h:
            bad.append(f"[10e] page block {f.split('site/livepatch/')[-1]} still has the colour wheel (retired): replace it with the profile cards")
    pf = R + f'config/profiles/{s}.json'
    if not os.path.exists(pf):
        bad.append(f"[10e] no approved profile for {s}: her profile-text approval comes BEFORE go-live (draft: config/profiles/{s}-text-draft.json; ask her on every message until answered)")
    else:
        try:
            if not json.load(open(pf, encoding='utf-8')).get('approved_by_tiffany') and s not in ('deco-indigo','deco-lagoon','deco-mulberry','sadie-jane','juniper','papaya-spritz'):
                bad.append(f"[10e] config/profiles/{s}.json has no approved_by_tiffany: profile text goes through her first")
        except Exception as e:
            bad.append(f"[10e] config/profiles/{s}.json unreadable: {e}")
    return bad


def main(a):
    if a and a[0] == '--refresh-live':
        print('live albums:', ', '.join(refresh_live())); return 0
    if a and a[0] == '--in-progress':
        fails = 0
        for s in in_progress():
            bad, _ = check(s)
            if bad:
                fails += 1
                print(f'ALBUM GATE FAIL {s} ({len(bad)} missing): ' + bad[0][:150])
        # [10d] Tiffany Dec 2 11:17pm ('Why didn't you publish the Beaumont album today?'): an album she has
        # finished reviewing (last round done) with NO go-live slot is a FAIL, so it can never sit silent again.
        for s in in_progress() + [x for x in os.listdir(R + 'config/album-records') if False]:
            rec = record(s) or {}
            rr = rec.get('rounds') or []
            sys.path.insert(0, R + 'scripts/albumreview')
            import hq_albums as _HA0
            _ls = _HA0.last_send(rec)
            if _ls and _ls[1] > len(rr): continue  # a newer round is sent and waiting on her: not done yet (Dec 10)
            if rr and rr[-1].get('done') and not rec.get('live') and slot_check(s) and 'no go-live slot' in slot_check(s)[0]:
                fails += 1
                print(f'ALBUM GATE FAIL {s}: [10d] review DONE ({rr[-1].get("applied_at","?")[:10]}) but no go-live slot: write it in config/album-launch-slots.json and build the launch kit NOW')
        # [10g] Tiffany Dec 10 10:53am (Year of the Goat round 2 sent, never on her HQ Albums tab): every review page sent
        # or republished must be on HQ Albums (hq/albums rows[] + items[] review-sent with its round) in the same run.
        sys.path.insert(0, R + 'scripts/albumreview')
        import hq_albums as _HA
        for b in _HA.problems():
            fails += 1
            print('ALBUM GATE FAIL ' + b)
        if not fails: print('ALBUM GATE PASS: every album in progress has steps 1-8 on record')
        return 1 if fails else 0
    if not a: sys.exit(__doc__)
    bad, proof = check(a[0])
    sys.path.insert(0, R + 'scripts/albumreview')
    import hq_albums as _HA
    bad += _HA.problems(a[0])  # [10g] review page on HQ Albums
    if '--golive' in a: bad += golive(a[0]) + slot_check(a[0])
    if bad:
        print(f'ALBUM GATE FAIL {a[0]} ({len(bad)}):'); [print('  ' + b) for b in bad]; return 1
    if proof.get('variety_warning'): print('WARNING (variety): ' + proof['variety_warning'])
    print(f'ALBUM GATE PASS {a[0]}: steps 1-8 on record' + (f", {len((record(a[0]) or {}).get('bringins', []))} bring-ins closed (go-live)" if '--golive' in a else '')); return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
