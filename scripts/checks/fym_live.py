"""What the LIVE Find Your Mat-ch actually carries (Tiffany Dec 10 11:38am, Year of the Goat: "Nope, the tiles are not there. AND I was
told this item was DONE on my review page.").

The review page's step 1 ("Tiles ready in Find Your Mat-ch") used to tick on config/album-fym-sets.json + a wall colour alone: a
mapping, not the app. From now on a step that says something is IN Find Your Mat-ch reads the live build:
  site-app/live.json on branch fym-site-preview (the pointer the page block reads) -> its pinned index.html -> const D
  -> set slugs (visible, not hid) + mat keys (not hid).
Result cached in config/fym-live-cache.json {version, index, read_at, sets[], mats[]} so an offline run still answers from the last real
read (and says how old it is). Never answers 'live' from a config mapping.

  live(refresh=True) -> dict        has_set(slug) -> bool|None (None = never read)        has_mat(key) -> bool|None
CLI: python3 scripts/checks/fym_live.py [--set <slug>] [--mat <key>]"""
import json, os, sys, re, subprocess, datetime
R = os.environ.get('MM_REPO') or '/home/claude/mahjmatchmaker-data/'
CACHE = R + 'config/fym-live-cache.json'
PTR = 'https://raw.githubusercontent.com/tiffanybrie/mahjmatchmaker-data/fym-site-preview/site-app/live.json'


def _get(u, t=60):
    return subprocess.run(['curl', '-sL', '--max-time', str(t), '-A', 'Mozilla/5.0 mm-check', u], capture_output=True, text=True).stdout


def _read_git(ptr):
    # jsDelivr/raw can be blocked (cloud sessions): read the same pinned build through git
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fym_live_check as _C
    m = re.search(r'@([0-9a-f]{40})/(site-app/[^/]+/index\.html)', ptr['index'])
    r = _C._git('show', f'{m.group(1)}:{m.group(2)}')
    if r.returncode:
        _C._git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', m.group(1)); r = _C._git('show', f'{m.group(1)}:{m.group(2)}')
    return r.stdout.decode('utf8', 'replace')


def read_live():
    try: ptr = json.loads(_get(PTR, 30))
    except Exception:
        import fym_live_check as _C; ptr = _C._live_json()
    h = _get(ptr['index'], 120)
    if 'const D=' not in h: h = _read_git(ptr)
    i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).index('const D=') + 8
    D, _ = json.JSONDecoder().raw_decode(h[i:])
    T = D.get('tiles', {})
    sets = sorted(s['slug'] for s in D['sets'] if s.get('slug') and not s.get('hid') and not (T.get(s.get('tile')) or {}).get('hid'))
    mats = sorted(k for k, m in D['mats'].items() if not m.get('hid'))
    ver = (re.search(r'Find Your Mat-ch (\d+\.\d+(?:\.\d+)?)', h) or [None, ptr.get('version')])[1]
    return {'version': ver, 'index': ptr['index'], 'read_at': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
            'sets': sets, 'mats': mats}


def live(refresh=True):
    if refresh:
        try:
            d = read_live(); json.dump(d, open(CACHE, 'w'), indent=0); return d
        except Exception as e:
            print('fym_live: live read failed, using cache:', e, file=sys.stderr)
    try: return json.load(open(CACHE))
    except Exception: return None


def has_set(slug, refresh=True):
    d = live(refresh); return None if d is None else slug in d['sets']


def has_mat(key, refresh=True):
    d = live(refresh); return None if d is None else key in d['mats']


if __name__ == '__main__':
    a = sys.argv[1:]; d = live(True)
    if d is None: sys.exit('fym_live: no live read and no cache')
    print('live', d['version'], d['read_at'], len(d['sets']), 'sets', len(d['mats']), 'mats')
    if '--set' in a: s = a[a.index('--set') + 1]; print('set', s, 'LIVE' if s in d['sets'] else 'NOT IN THE LIVE APP')
    if '--mat' in a: k = a[a.index('--mat') + 1]; print('mat', k, 'LIVE' if k in d['mats'] else 'NOT IN THE LIVE APP')
