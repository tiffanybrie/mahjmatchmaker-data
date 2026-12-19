"""fym_live_check: "in Find Your Mat-ch" means IN THE LIVE BUILD, never a config entry or a hand-set flag.

Tiffany Dec 10 11:38am: Year of the Goat's review page showed "Tiles ready in Find Your Mat-ch" as DONE while the live app
(1.25.17) had no Goat set and no Goat mat. Cause: album_gate [1] and build_review step 1 counted
config/album-fym-sets.json (slug) + config/tableview-back-colors.json (walls) as "in the app".

Live = the build site-app/live.json names on branch fym-site-preview (what the website's Find Your Mat-ch page loads).
Keys: D.sets[].slug (tile sets), D.mats keys (mats). Cached per live version in docs/status/fym-live-keys.json.

Usage:
  python3 scripts/checks/fym_live_check.py            every album: its FYM set (and record fym_mats) in the live build?
  python3 scripts/checks/fym_live_check.py <set>      one album
  python3 scripts/checks/fym_live_check.py --refresh  re-read the live build even if the cache matches
Imported by album_gate ([1L]) and build_review (step 1 shows DONE only when live)."""
import json, os, re, subprocess, sys, datetime as dt
R = os.environ.get('MM_REPO') or ('/home/claude/mahjmatchmaker-data/' if os.path.isdir('/home/claude/mahjmatchmaker-data') else os.getcwd().rstrip('/') + '/')
CACHE = 'docs/status/fym-live-keys.json'
_mem = {}


def _git(*a, timeout=240):
    return subprocess.run(['git', '-C', R, *a], capture_output=True, timeout=timeout)


STALE = {}


def _live_json():
    # Dec 10 2:15pm: right after live.json moved to 1.25.18 this check still read 1.25.17 from a stale local ref.
    # Always fetch the pointer first; a failed fetch is reported (STALE) and the local copy is used only as a fallback.
    f = _git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', '+fym-site-preview:refs/remotes/origin/fym-site-preview', timeout=120)
    STALE['fetch_failed'] = f.returncode != 0
    r = _git('show', 'refs/remotes/origin/fym-site-preview:site-app/live.json')
    if r.returncode: raise RuntimeError('cannot read site-app/live.json on fym-site-preview')
    return json.loads(r.stdout)


def live(refresh=False):
    """{'version', 'index', 'sets': set(slugs), 'mats': set(keys)} of the LIVE build. Raises if it cannot be read:
    a check that cannot see the live build must FAIL, never pass."""
    if 'v' in _mem and not refresh: return _mem['v']
    lj = _live_json()
    if STALE.get('fetch_failed'): print('fym_live_check: could not fetch fym-site-preview; using the local copy of live.json', file=sys.stderr)
    try: c = json.load(open(R + CACHE))
    except Exception: c = {}
    if not refresh and c.get('index') == lj['index']:
        out = {'version': c['version'], 'index': c['index'], 'sets': set(c['sets']), 'mats': set(c['mats'])}
    else:
        m = re.search(r'@([0-9a-f]{40})/(site-app/[^/]+/index\.html)', lj['index'])
        if not m: raise RuntimeError(f"live.json index is not a pinned build: {lj['index']}")
        r = _git('show', f'{m.group(1)}:{m.group(2)}')
        if r.returncode:
            _git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', m.group(1))
            r = _git('show', f'{m.group(1)}:{m.group(2)}')
        if r.returncode:
            r2 = subprocess.run(['curl', '-sf', '--max-time', '60', lj['index']], capture_output=True)
            if r2.returncode: raise RuntimeError(f'cannot read the live build {lj["index"]}')
            h = r2.stdout.decode('utf8', 'replace')
        else:
            h = r.stdout.decode('utf8', 'replace')
        i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).find('const D=')
        if i < 0: raise RuntimeError('live build has no const D=')
        D, _ = json.JSONDecoder().raw_decode(h[i + 8:])
        out = {'version': lj.get('version'), 'index': lj['index'], 'sets': {s.get('slug') for s in D.get('sets', [])}, 'mats': set(D.get('mats', {}))}
        try:
            os.makedirs(R + 'docs/status', exist_ok=True)
            json.dump({'version': out['version'], 'index': out['index'], 'at': dt.datetime.now().isoformat(timespec='seconds'),
                       'sets': sorted(out['sets']), 'mats': sorted(out['mats'])}, open(R + CACHE, 'w'), indent=0)
        except Exception: pass
    _mem['v'] = out
    return out


def problems(s):
    """[1L] the album's FYM set (config/album-fym-sets.json colorcards.<s>) and every record fym_mats key must be in the live build."""
    try: L = live()
    except Exception as e: return [f'[1L] {s}: cannot read the live Find Your Mat-ch build ({e}); not counted as in the app']
    afs = json.load(open(R + 'config/album-fym-sets.json'))
    slug = (afs.get('colorcards') or {}).get(s)
    bad = []
    if slug and slug not in L['sets']:
        bad.append(f"[1L] {s}: tile set '{slug}' is NOT in live Find Your Mat-ch {L['version']}: release it (gate, QA, three places) before any page says it is in the app")
    try: rec = json.load(open(R + f'config/album-records/{s}.json'))
    except Exception: rec = {}
    for k in rec.get('fym_mats') or []:
        if k not in L['mats']: bad.append(f"[1L] {s}: mat '{k}' is NOT in live Find Your Mat-ch {L['version']}")
    return bad


def main(a):
    if '--refresh' in a: live(refresh=True); a = [x for x in a if x != '--refresh']
    sets = a or sorted((json.load(open(R + 'config/album-fym-sets.json')).get('colorcards') or {}))
    bad = [b for s in sets for b in problems(s)]
    L = live()
    print('\n'.join(bad) if bad else f"FYM LIVE PASS [1L]: {len(sets)} album sets checked against live {L['version']} ({len(L['sets'])} sets, {len(L['mats'])} mats)")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
