"""Read the LIVE Find Your Mat-ch build (not config lists): fym-site-preview site-app/live.json -> the pinned index.html, through git
(jsDelivr is blocked from cloud sessions). A check that cannot read the live build must FAIL, never pass: every reader raises.
Also loads modules that live only on the live branch (origin/live), e.g. scripts/checks/fym_backs_check.py."""
import importlib.util, json, pathlib, re, subprocess, sys, tempfile

R = pathlib.Path(__file__).resolve().parents[2]


def git(*a, timeout=240):
    return subprocess.run(['git', '-C', str(R), *a], capture_output=True, timeout=timeout)


def live_json():
    f = git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', '+fym-site-preview:refs/remotes/origin/fym-site-preview', timeout=180)
    r = git('show', 'refs/remotes/origin/fym-site-preview:site-app/live.json')
    if r.returncode: raise RuntimeError('cannot read site-app/live.json on fym-site-preview')
    lj = json.loads(r.stdout)
    lj['_fetch_failed'] = f.returncode != 0
    return lj


def live_D():
    """(D, live.json) of the live build"""
    lj = live_json()
    m = re.search(r'@([0-9a-f]{40})/(site-app/[^/]+/index\.html)', lj['index'])
    if not m: raise RuntimeError('live.json index is not pinned: ' + lj['index'])
    r = git('show', f'{m.group(1)}:{m.group(2)}')
    if r.returncode:
        git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', m.group(1))
        r = git('show', f'{m.group(1)}:{m.group(2)}')
    if r.returncode: raise RuntimeError('cannot read the live build ' + lj['index'])
    h = r.stdout.decode('utf8', 'replace')
    # Dec 22: since the data split (1.25.30, Dec 19) the page holds only the start-screen part of D (`const D=FYMLAZY.dfull(...`);
    # the rest lives in c/d/*.json. Reading it by hand failed with a JSON error and the backs stall alarm went blind for 3 days.
    # Read every page through the live branch's own builder/fym_dsplit.full_html, as the RUNBOOK says every tool must.
    if 'FYMLAZY.dfull(' in h:
        ds = live_branch_module('builder/fym_dsplit.py', 'fym_dsplit_live')
        for c in set(re.findall(r'mahjmatchmaker-data@([0-9a-f]{40})/', h)):
            if git('cat-file', '-e', c).returncode: git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', c, timeout=240)
        # Jan 2 2027: full_html fetched each c/d/*.json from raw.githubusercontent one by one and got HTTP 429 (partner and backs
        # alarms both went blind). The commits are already fetched above, so serve raw.githubusercontent URLs from git instead.
        import urllib.request as _ur, io as _io
        _orig = _ur.urlopen
        def _git_open(req, *a, **k):
            url = getattr(req, 'full_url', req)
            mm = re.match(r'https://raw\.githubusercontent\.com/[^/]+/[^/]+/([0-9a-f]{40})/(.+)$', str(url))
            if mm:
                g = git('show', f'{mm.group(1)}:{mm.group(2)}')
                if not g.returncode:
                    b = _io.BytesIO(g.stdout); b.status = 200; b.getcode = lambda: 200
                    b.__enter__ = lambda *x: b; b.__exit__ = lambda *x: False
                    return b
            return _orig(req, *a, **k)
        _ur.urlopen = _git_open
        try: h = ds.full_html(h)
        finally: _ur.urlopen = _orig
        if 'FYMLAZY.dfull(' in h: raise RuntimeError('live build is split and could not be joined (builder/fym_dsplit.full_html)')
    i = h.find('const D=')
    if i < 0: raise RuntimeError('live build has no const D=')
    return json.JSONDecoder().raw_decode(h, i + 8)[0], lj


def live_branch_file(path):
    git('fetch', '-q', 'origin', 'partner-catalogs-sqsp:refs/remotes/origin/live', timeout=240)
    r = git('show', 'refs/remotes/origin/live:' + path)
    if r.returncode: raise RuntimeError('cannot read origin/live:' + path)
    return r.stdout


def live_branch_module(path, name):
    d = tempfile.mkdtemp(prefix='livemod_')
    p = pathlib.Path(d) / (name + '.py')
    p.write_bytes(live_branch_file(path))
    spec = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.R = str(R) + '/'
    return m
