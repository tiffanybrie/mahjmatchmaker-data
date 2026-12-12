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
