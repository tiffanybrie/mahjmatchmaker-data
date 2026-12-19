#!/usr/bin/env python3
"""Swipe-book gate. A tile-set swipe book is NOT written or published unless this passes (exit 0).

Why (Tiffany, Oct 29 12:35pm): "you're only as good as the rules we create... if we created the rule and
you're just not following it, where do I go from there?" The Sunday Sets book went out without colour cards,
without the Tiles & Tablescapes recs and from the old narrow pool, although the rules existed. So the rules
live here, in code, and build_book.py + finish_patch.py refuse to write a book that fails.

Checks, for every tile-set group in a tile-mode book (D.mode == 'tile'):
  [a] colour card first: the set is in config/colorcards.json or has a card in assets/colorcards/<set>/ (doc 86 / 86b: colour card BEFORE the swipe).
  [b] TNT recs: the set has a record in config/tnt-recs.json, and every rec that is allowed (partner brand,
      or on builder/fym_flags/nonpartner_allow.json), visible in FYM, not holiday and has an fym_key is in the
      deck AHEAD of every non-TNT mat, labelled "TNT rec · <mat> · brand".
  [c] FYM photos: every mat item carries its FYM key (item.key, in config/fym-mats-snapshot.json) and
      item.ph in PH_OK (the FYM photo, its full-res twin matched by build_book, or a canonical override).
  [d] no holiday / hidden / skip-list (tiffany-skip-list.json) / Mahjong Studios / Splash of Color mats.
  [e] widest pool: D.pool = {src: 'fym-full-measured', n: <mats ranked>} (the full FYM catalog ranked by
      measured colour shares). Missing, or the old TIGHT pull (Oct 19 matcolors.pull, cap 60), fails.
  [f] fresh snapshot (rules audit GA2, Oct 30): config/fym-mats-snapshot.json must be built from the NEWEST FYM build
      (site-app/fym-vNN on the fym-site-preview branch, or the top row of docs/FYM-VERSIONS.md). Older = FAIL: run
      scripts/swipe/fym_snapshot.py <newest FYM index.html> --version vNN, commit, then rebuild the book.
  [h] per-brand cap (Tiffany Nov 1): max 6 colour-match mats per brand per deck (TNT recs + her picks exempt); 50+ mat brands flagged.
  [g] no second book (Tiffany Oct 30 2:45am: she hates swiping twice): fail if D.col, or the product handle inside it
      (D.col minus the trailing "swipe"), is already in config/swipe-books.json with votes or status completed, unless
      this run is an update of that same book (--update-of <its artifact url>). Register every published book there.
  Holiday (Oct 30, GA2): uses the FYM `hol` flag (CLAUDE.md Oct 21 FINAL rule: only Christmas, Hanukkah, winter snow/ski).
      Halloween / Valentine's / Easter mats are NOT holiday and are no longer excluded by name.
Mat-mode books (groups are mats, items are tile sets) only get [e] skipped and a notice; [c]/[d] do not apply.

Usage: python3 scripts/swipe/book_gate.py <book index.html> [--snapshot config/fym-mats-snapshot.json]
Refresh the snapshot after every FYM publish: scripts/swipe/fym_snapshot.py <FYM index.html>.
"""
import sys, os, re, json

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PH_OK = {'fym', 'fym-hires', 'canon-override'}
ALIAS = {'sunday': 'sunday-tile-set'}
BANNED_BRANDS = {'mahjong studios', 'splash of color'}
HOLIDAY = re.compile(r"christmas|xmas|holly|yuletide|merriment|winterberry|nutcracker|sugarplum|\bclara\b|santa|noel|jingle|"
                     r"candy cane|winter wonderland|mistletoe|reindeer|snowflake|hanukkah", re.I)


def _newest_fym():
    """Newest internal FYM build number (int) from the fym-site-preview branch, else docs/FYM-VERSIONS.md."""
    import subprocess
    best = None
    try:
        subprocess.run(['git', '-C', REPO, 'fetch', '-q', 'origin', 'fym-site-preview:refs/remotes/origin/fym-site-preview'],
                       timeout=60, capture_output=True)
        out = subprocess.run(['git', '-C', REPO, 'ls-tree', '--name-only', 'origin/fym-site-preview', 'site-app/'],
                             capture_output=True, text=True, timeout=30).stdout
        nums = [int(n) for n in re.findall(r'fym-v(\d+)', out)]
        best = max(nums) if nums else None
    except Exception:
        pass
    try:
        rows = re.findall(r'^\|\s*Version [0-9.]+\s*\|\s*v(\d+)', open(os.path.join(REPO, 'docs', 'FYM-VERSIONS.md')).read(), re.M)
        if rows:
            best = max([best or 0] + [int(r) for r in rows])
    except Exception:
        pass
    return best


def load_D(path):
    h = open(path).read()
    i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8
    return json.JSONDecoder().raw_decode(h[i:])[0]


def _dup_book(D, update_of=None):
    """[g] Return a failure string if this book duplicates a registered book that already has votes."""
    try:
        reg = json.load(open(os.path.join(REPO, 'config', 'swipe-books.json'))).get('books', {})
    except Exception:
        return None
    col = (D.get('col') or '').strip().lower()
    if not col:
        return None
    handle = re.sub(r'swipe$', '', col)
    for k, b in reg.items():
        bh = (b.get('handle') or re.sub(r'swipe$', '', k)).lower()
        if k.lower() == col or (handle and bh == handle):
            if update_of and update_of.rstrip('/') == (b.get('url') or '').rstrip('/'):
                return None
            if b.get('votes') or b.get('status') == 'completed':
                return (f"[g] a swipe book for this product already exists with her votes: {b.get('url')} ({k}, {b.get('status')} "
                        f"{b.get('completed', '')}). Reuse it (and its votes); don't make her swipe twice. Updating that book? pass --update-of <url>")
    return None


BRAND_CAP = 6  # Tiffany Nov 1 4:50am: max colour-match mats per brand per book (TNT recs + her picks exempt)

def gate(path, snap_path=None, update_of=None):
    F, notes = [], []
    D = load_D(path)
    _d = _dup_book(D, update_of)
    if _d:
        F.append(_d)
    _snapd = json.load(open(snap_path or os.path.join(REPO, 'config', 'fym-mats-snapshot.json')))
    snap = _snapd['mats']
    _new = _newest_fym()
    _sv = re.match(r'v?(\d+)', str(_snapd.get('fym_version') or ''))
    if _new and (not _sv or int(_sv.group(1)) < _new):
        F.append(f"[f] FYM snapshot is from {_snapd.get('fym_version') or 'an unknown build'} ({_snapd.get('built')}) but the newest FYM is v{_new}: "
                 f"run scripts/swipe/fym_snapshot.py <fym-v{_new} index.html> --version v{_new} and rebuild")
    cards = json.load(open(os.path.join(REPO, 'config', 'colorcards.json')))['sets']
    tnt = json.load(open(os.path.join(REPO, 'config', 'tnt-recs.json')))['sets']
    na = json.load(open(os.path.join(REPO, 'builder', 'fym_flags', 'nonpartner_allow.json')))
    na_brands = {b.lower() for b in (na.get('brands') or {})}
    na_mats = set((na.get('mats') or {}).keys())
    skip = json.load(open(os.path.join(REPO, 'tiffany-skip-list.json')))['mats']
    skip_h = {(s.get('handle') or '').lower() for s in skip if s.get('handle')}
    mode = D.get('mode', 'tile')
    if mode != 'tile':
        notes.append(f"mode={mode}: tile-set checks [a][b][c][d] apply to tile-mode books only")
    else:
        pool = D.get('pool') or {}
        if pool.get('src') != 'fym-full-measured' or not isinstance(pool.get('n'), int) or pool.get('n', 0) < 200:
            F.append(f"[e] pool is not the widest one (D.pool={pool!r}); rank the FULL FYM catalog by measured colour shares and record D.pool={{src:'fym-full-measured',n:...}}")
    items = {x['id']: x for x in D.get('items', [])}
    order = D.get('order') or {}

    def allowed(m, key):
        bn = (m.get('bn') or '').lower()
        return m.get('pa') or bn in na_brands or key in na_mats

    for g in D.get('groups', []):
        gid = re.sub(r'^(hol-|vault-|ret-)', '', g['id'])
        gid = ALIAS.get(gid, gid)
        if mode != 'tile':
            continue
        _cd = os.path.join(REPO, 'assets', 'colorcards', gid)
        if gid not in cards and not (os.path.isdir(_cd) and any(f.endswith(('.jpg', '.png')) for f in os.listdir(_cd))):
            F.append(f"[a] {g.get('label', gid)}: no colour card in config/colorcards.json (doc 86b: colour card BEFORE the swipe)")
        rec = tnt.get(gid)
        ids = order.get(g['id']) or [x['id'] for x in D.get('items', [])]
        if not rec:
            F.append(f"[b] {g.get('label', gid)}: no TNT recs record in config/tnt-recs.json (search Tiles & Tablescapes first)")
        else:
            need = [r for r in rec.get('recs', []) if r.get('fym_key') in snap and not snap[r['fym_key']]['hid']
                    and not snap[r['fym_key']]['hol'] and not HOLIDAY.search(r.get('note', '')) and allowed(snap[r['fym_key']], r['fym_key'])]
            keyed = {items[i].get('key'): (n, items[i]) for n, i in enumerate(ids) if i in items and items[i].get('key')}
            pos = []
            for r in need:
                hit = keyed.get(r['fym_key'])
                if not hit:
                    F.append(f"[b] {g.get('label', gid)}: TNT rec {r['mat']} ({r['brand']}) is in FYM but not in the deck"); continue
                n, it = hit; pos.append(n)
                if not (it.get('label') or '').startswith('TNT rec · '):
                    F.append(f"[b] {g.get('label', gid)}: TNT rec {r['mat']} not labelled 'TNT rec · <mat> · brand' ({it.get('label')!r})")
            if pos and max(pos) >= len(pos):
                F.append(f"[b] {g.get('label', gid)}: TNT recs do not lead the deck (positions {sorted(pos)})")
        for i in ids:
            it = items.get(i)
            if not it:
                continue
            # NARROW EXCEPTION (Tiffany Oct 29 1:18pm + 1:20pm, docs/ANSWERS.md): TNT recs she asked to SEE that are not in
            # FYM -- non-partner brands (np) or retired partner mats with no FYM photo (ret) -- may use the brand's own
            # product photo / a found retired image (item.src) instead of an FYM key/photo. They must be tnt:true, carry
            # src, be labelled 'TNT rec · ...' and not be holiday. Everything else stays enforced.
            if it.get('tnt') and (it.get('np') or it.get('ret')) and it.get('src'):
                if not (it.get('label') or '').startswith('TNT rec · '):
                    F.append(f"[b] {g.get('label', gid)} · {it.get('label', i)}: TNT exception item not labelled 'TNT rec · ...'")
                if HOLIDAY.search(it.get('label') or ''):
                    F.append(f"[d] {g.get('label', gid)} · {it.get('label', i)}: holiday")
                continue
            key = it.get('key')
            if not key or key not in snap:
                F.append(f"[c] {g.get('label', gid)} · {it.get('label', i)}: no FYM key (item.key) in the FYM snapshot"); continue
            if it.get('ph') not in PH_OK:
                F.append(f"[c] {g.get('label', gid)} · {it.get('label', i)}: photo is not the FYM photo (item.ph={it.get('ph')!r})")
            m = snap[key]
            why = ('holiday' if m['hol'] or HOLIDAY.search(m.get('n') or '') else 'hidden in FYM' if m['hid'] else
                   'banned brand' if (m.get('bn') or '').lower() in BANNED_BRANDS else
                   'skip list' if key.split('/')[-1].lower() in skip_h else '')
            if why:
                F.append(f"[d] {g.get('label', gid)} · {m.get('n')} ({m.get('bn')}): {why}")
        # [h] Tiffany Nov 1 4:50am: per-brand cap. At most 6 colour-match mats per brand in one deck (TNT recs and her own picks
        # exempt), so a brand with a huge catalog (Let's Be Besties) never buries a book. Brands with 50+ visible FYM mats are flagged.
        if mode == 'tile':
            _cnt = {}
            for i in ids:
                it = items.get(i)
                if not it or it.get('tnt') or it.get('her') or (it.get('label') or '').startswith('TNT rec · '): continue
                m = snap.get(it.get('key') or '') or {}
                b = m.get('bn') or (it.get('label') or '').split(' · ')[-1]
                _cnt[b] = _cnt.get(b, 0) + 1
            _over = {b: n for b, n in _cnt.items() if n > BRAND_CAP}
            if _over: F.append(f"[h] {g.get('label', gid)}: more than {BRAND_CAP} colour-match mats from one brand {_over} (rank them, keep the brand's top {BRAND_CAP}, mix brands)")
    # [n] Tiffany Nov 5 12:42am (STANDING): "you cut off the mat titles for me all the time... I need to learn the mats".
    # Every mat card shows its FULL name and brand: no ellipsis / line-clamp / nowrap+hidden on any text in the book.
    _html = open(path, encoding='utf-8').read()
    for _pat, _what in [(r'text-overflow\s*:\s*ellipsis', 'text-overflow:ellipsis'), (r'line-clamp\s*:', 'line-clamp'),
                        (r'white-space\s*:\s*nowrap[^}]*overflow\s*:\s*hidden|overflow\s*:\s*hidden[^}]*white-space\s*:\s*nowrap', 'nowrap + overflow:hidden')]:
        if re.search(_pat, _html):
            F.append(f"[n] the book's CSS cuts text off ({_what}): mat names and brands must show in full (wrap them), never truncated")
    for _it in D.get('items', []):
        _lab = (_it.get('label') or '')
        if _lab.endswith(('…', '...')):
            F.append(f"[n] item {_it.get('id')}: label is shortened ('{_lab}'): show the full mat name + brand"); break
    _bc = {}
    for _k, _m in snap.items():
        if not _m.get('hid'): _bc[_m.get('bn')] = _bc.get(_m.get('bn'), 0) + 1
    _big = sorted(b for b, n in _bc.items() if b and n >= 50)
    if _big: notes.append(f"[h] big-catalog brands (50+ FYM mats, capped at {BRAND_CAP} per book): " + ', '.join(_big))
    return F, notes


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    snap = sys.argv[sys.argv.index('--snapshot') + 1] if '--snapshot' in sys.argv else None
    if snap in a:
        a.remove(snap)
    upd = sys.argv[sys.argv.index('--update-of') + 1] if '--update-of' in sys.argv else None
    if upd in a:
        a.remove(upd)
    if not a:
        print(__doc__); sys.exit(2)
    F, notes = gate(a[0], snap, upd)
    for n in notes:
        print('BOOK GATE NOTE: ' + n)
    if F:
        print(f"BOOK GATE: FAIL ({len(F)} problems) — do not publish this book")
        for f in F[:80]:
            print('  ' + f)
        if len(F) > 80:
            print(f'  ... {len(F) - 80} more')
        sys.exit(1)
    print('BOOK GATE: PASS')


if __name__ == '__main__':
    main()
