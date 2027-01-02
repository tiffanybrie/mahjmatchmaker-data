"""Full-size Find Your Mat-ch mat photos, read straight from git (no network).

The website copy of FYM (branch fym-site-preview, site-app/fym-vNN/index.html) loads mat photos ('f': 'm/1045.webp')
from packed chunk files mc/<c>.webp, c = number // MCN. Each chunk = webp blobs + a JSON index {f: [offset, len]} + a
4-byte little-endian index length at the end. Newer chunks live in the folders the page's loadMC() names (pinned
commits); older ones in site-app/fym-v72 | fym-oct21d | fym-v71 /mc/.

  from fym_images import image_bytes
  b = image_bytes(['m/1045.webp', ...])   # {f: webp bytes}
CLI: python3 scripts/albumreview/fym_images.py <outdir> m/1045.webp [...]"""
import json, re, struct, subprocess, sys, os
R = '/home/claude/mahjmatchmaker-data/'
BRANCH = 'origin/fym-site-preview'


def _git(spec):
    return subprocess.run(['git', '-C', R, 'show', spec], capture_output=True).stdout


def latest_index():
    # Nov 21 2026: the LIVE build is whatever site-app/live.json names (fym-v122-7 style folders do not sort by number).
    try:
        lj = json.loads(_git(f'{BRANCH}:site-app/live.json')); m = re.search(r'@([0-9a-f]{40})/(site-app/[^/]+)/index\.html', lj['index'])
        h = _git(f'{m.group(1)}:{m.group(2)}/index.html') or _git(f'{BRANCH}:{m.group(2)}/index.html')
        if h: return m.group(2), h.decode('utf8', 'replace')
    except Exception: pass
    names = subprocess.run(['git', '-C', R, 'ls-tree', '--name-only', BRANCH, 'site-app/'], capture_output=True, text=True).stdout.split()
    v = max((n for n in names if re.match(r'site-app/fym-v\d+$', n)), key=lambda n: int(n.split('-v')[1]))
    return v, _git(f'{BRANCH}:{v}/index.html').decode('utf8', 'replace')


def _rules(h):
    mcn = int(re.search(r'MCN=(\d+)', h).group(1))
    seg = h[h.index('MCP[c]=(MCB.has(c)?fetch('):][:12000]
    rules = []
    for m in re.finditer(r"\(?(c(?:===\d+(?:\|\|c===\d+)*|>=\d+&&c<=\d+))\)?\?'https://cdn\.jsdelivr\.net/gh/[^@]+@([0-9a-f]+)/([^']+)'", seg):
        nums = list(map(int, re.findall(r'\d+', m.group(1))))
        s = set(range(nums[0], nums[1] + 1)) if '>=' in m.group(1) else set(nums)
        rules.append((s, m.group(2), m.group(3)))
    return mcn, rules


def _unpack(b):
    n = struct.unpack('<I', b[-4:])[0]
    idx = json.loads(b[-4 - n:-4])
    return {f: b[a:a + l] for f, (a, l) in idx.items()}


def image_bytes(fs):
    v, h = latest_index()
    mcn, rules = _rules(h)
    want = {}
    for f in fs:
        want.setdefault(int(re.search(r'(\d+)', f).group(1)) // mcn, []).append(f)
    out = {}
    for c, group in want.items():
        cands = [f'{sha}:{p}mc/{c}.webp' for s, sha, p in rules if c in s]
        try:   # Dec 30 2026: the branch head no longer carries fym-v72; live.json 'base' pins the commit that does
            bm = re.search(r'@([0-9a-f]{40})/(site-app/[^/]+)/', json.loads(_git(f'{BRANCH}:site-app/live.json'))['base'])
            if not _git(f'{bm.group(1)}:{bm.group(2)}/mc/{c}.webp'):
                subprocess.run(['git', '-C', R, 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'github', bm.group(1)], capture_output=True)
            cands.append(f'{bm.group(1)}:{bm.group(2)}/mc/{c}.webp')
        except Exception: pass
        cands += [f'{BRANCH}:{v}/mc/{c}.webp'] + [f'{BRANCH}:site-app/{o}/mc/{c}.webp' for o in ('fym-v72', 'fym-oct21d', 'fym-v71')]
        for spec in cands:
            b = _git(spec)
            if not b: continue
            try: d = _unpack(b)
            except Exception: continue
            for f in group:
                if f in d and f not in out: out[f] = d[f]
            if all(f in out for f in group): break
    miss = [f for f in fs if f not in out]
    if miss:   # Jan 1 2027: photos added by the nightly releases live in the page's own chunk files, not in mc/ (537 of 2,101 mats had "no photo")
        import tempfile, glob
        t = tempfile.mkdtemp(); open(t + '/i.html', 'w').write(h)
        sys.path.insert(0, R + 'scripts/fym/auto'); from common import load
        h, _, _, D = load(t + '/i.html'); open(t + '/i.html', 'w').write(h); byf = {m['f']: k for k, m in D['mats'].items() if m.get('f')}
        K = {f.replace('/', '__').rsplit('.', 1)[0]: byf[f] for f in miss if f in byf}; json.dump(K, open(t + '/k.json', 'w'))
        if K:
            subprocess.run([sys.executable, R + 'scripts/albumcard/fym_mat_photos.py', t + '/i.html', t + '/o', t + '/k.json'], capture_output=True)
            for p in glob.glob(t + '/o/*'): out[os.path.basename(p).rsplit('.', 1)[0].replace('__', '/') + '.webp'] = open(p, 'rb').read()
    return out


if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    got = image_bytes(sys.argv[2:])
    for f, b in got.items(): open(os.path.join(o, f.replace('/', '_')), 'wb').write(b)
    print(len(got), 'of', len(sys.argv[2:]))
