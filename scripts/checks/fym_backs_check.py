#!/usr/bin/env python3
"""TABLE VIEW WALLS GATE (Tiffany Dec 11 2026, after docs/fym/backs-audit-2026-12-11.md found 301 of 388 visible FYM tile sets
drawing flat-colour or one-tiny-crop walls): "no tile set ships to FYM with flat walls. It needs either a real back patch or an
explicit flagged exception with a reason (e.g. 'no photo shows the back')."

A visible tile set passes when its D.tv.backs entry is:
  REAL   a sprite (s), or a patch image (p) of 100 px or more on BOTH sides (a lazy placeholder carries its real width/height)
or it is listed in config/fym-backs-exceptions.json:
  exceptions{slug: {reason, by, date}}   explicit, flagged, with a reason of at least 12 characters (shown in the report)
  backlog{slug: {brand, kind, since}}     the Dec 12 2026 baseline (sets that were already flat when the gate went in).
                                          FROZEN: since must be <= backlog_frozen; the list can only shrink. A set added to the
                                          backlog after the freeze FAILS, so a new brand cannot hide its flat walls there.
Everything else (FLAT colour only, TINY crop under 100 px, NONE = no backs entry, walls off, UNREAD = the patch file cannot be
opened, so it cannot be shown to be real) FAILS.

Usage: fym_backs_check.py <build_dir|index.html|--live> [--json out.json] [--brands]
  --live    read the live build (fym-site-preview site-app/live.json -> pinned index, through git)
  --brands  print the per-brand table (not real / of) used by the backs ledger
Exit 1 when any set fails. builder/fym_gate.py runs it as check [177]."""
import base64, collections, io, json, os, re, subprocess, sys, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
EXC = R + 'config/fym-backs-exceptions.json'
MIN = 100


_DC = {}


def _url_dims(u):
    """patch shipped as a file (1.25.22+): a pinned jsDelivr URL; read the image through git (jsDelivr is blocked here)"""
    if u in _DC: return _DC[u]
    m = re.search(r'@([0-9a-f]{40})/(.+?)(?:\?.*)?$', u)
    wh = (0, 0)
    if m:
        g = lambda: subprocess.run(['git', '-C', R, 'show', f'{m.group(1)}:{m.group(2)}'], capture_output=True, timeout=120)
        r = g()
        if r.returncode:
            subprocess.run(['git', '-C', R, 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', m.group(1)], capture_output=True, timeout=240)
            r = g()
        if not r.returncode:
            try:
                from PIL import Image
                wh = Image.open(io.BytesIO(r.stdout)).size
            except Exception: pass
    _DC[u] = wh
    return wh


BASE = None  # build dir, set by the gate: an unpinned build (V<n>PIN/ placeholders, scripts/fym/auto) has its patches as local files


def dims(u):
    if u.startswith('http'): return _url_dims(u)
    if re.match(r'V\d+PIN/', u):
        try:
            from PIL import Image
            return Image.open(os.path.join(BASE or '.', u)).size
        except Exception: return (0, 0)
    if u.startswith('data:image/svg'):
        s = urllib.parse.unquote(u)
        m = re.search(r"width=['\"](\d+)['\"]\s+height=['\"](\d+)", s)
        return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
    try:
        from PIL import Image
        return Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).size
    except Exception:
        return (0, 0)


def raw(u):
    """the patch file's bytes, or None (a lazy svg placeholder or an unreadable file); for gate [178] (wall_patch_check)"""
    try:
        if u.startswith('http'):
            m = re.search(r'@([0-9a-f]{40})/(.+?)(?:\?.*)?$', u)
            if not m: return None
            g = lambda: subprocess.run(['git', '-C', R, 'show', f'{m.group(1)}:{m.group(2)}'], capture_output=True, timeout=120)
            r = g()
            if r.returncode:
                subprocess.run(['git', '-C', R, 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', m.group(1)], capture_output=True, timeout=240); r = g()
            return r.stdout if not r.returncode else None
        if re.match(r'V\d+PIN/', u): return open(os.path.join(BASE or '.', u), 'rb').read()
        if u.startswith('data:image/svg'): return None
        return base64.b64decode(u.split(',', 1)[1])
    except Exception: return None


def image(u):
    from PIL import Image
    b = raw(u)
    try: return Image.open(io.BytesIO(b)) if b else None
    except Exception: return None


def kind(e):
    """('real'|'tiny'|'flat'|'none', 'WxH' or '')"""
    if not e: return 'none', ''
    if e.get('s'): return 'real', 'sprite'
    if e.get('p'):
        w, h = dims(e['p'])
        if (w, h) == (0, 0): return 'unread', 'patch image could not be read'
        return ('real' if min(w, h) >= MIN else 'tiny'), f'{w}x{h}'
    return 'flat', ''


def visible(D):
    T = D['tiles']
    return [s for s in D['sets'] if not (s.get('hid') or T.get(s['tile'], {}).get('hid'))]


def load_build(arg):
    if arg == '--live':
        sys.path.insert(0, R + 'scripts/checks')
        import fym_live_check as L
        lj = L._live_json()
        m = re.search(r'@([0-9a-f]{40})/(site-app/[^/]+/index\.html)', lj['index'])
        r = L._git('show', f'{m.group(1)}:{m.group(2)}')
        if r.returncode:
            L._git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', m.group(1))
            r = L._git('show', f'{m.group(1)}:{m.group(2)}')
        if r.returncode: raise RuntimeError('cannot read the live build ' + lj['index'])
        h, label = r.stdout.decode('utf8', 'replace'), 'live ' + str(lj.get('version'))
    else:
        p = os.path.join(arg, 'index.html') if os.path.isdir(arg) else arg
        h, label = open(p, encoding='utf-8').read(), p
    i = (h:=__import__('sys').path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../../builder')) or __import__('fym_dsplit').full_html(h)).find('const D=') + 8
    return json.JSONDecoder().raw_decode(h, i)[0], label


def check(D, exc=None):
    """returns (fails[], info{}) for a parsed build D"""
    exc = exc if exc is not None else json.load(open(EXC))
    ex, bl, frozen = exc.get('exceptions', {}), exc.get('backlog', {}), exc.get('backlog_frozen', '2026-12-12')
    backs = D.get('tv', {}).get('backs', {})
    fails, n = [], collections.Counter()
    by_brand = collections.defaultdict(lambda: collections.Counter())
    for s in visible(D):
        k, d = kind(backs.get(s['slug']))
        by_brand[s.get('maker', '?')]['of'] += 1
        if k == 'real': n['real'] += 1; continue
        by_brand[s.get('maker', '?')]['not_real'] += 1
        by_brand[s.get('maker', '?')][k] += 1
        if s['slug'] in ex:
            r = (ex[s['slug']] or {}).get('reason', '')
            if len((r or '').strip()) < 12: fails.append(f"{s['maker']}: {s['name']} ({s['slug']}) exception has no real reason")
            else: n['exception'] += 1
            continue
        if s['slug'] in bl:
            if str(bl[s['slug']].get('since', '9999')) > frozen:
                fails.append(f"{s['maker']}: {s['name']} ({s['slug']}) was added to the frozen backlog after {frozen}: cut a real back patch or flag an exception with a reason")
            else: n['backlog'] += 1
            continue
        fails.append(f"{s['maker']}: {s['name']} ({s['slug']}) walls are {k.upper()}{' ' + d if d else ''}: cut a real back patch "
                     f"(builder/table_view/patch_sheet_nov20.py) or flag it in config/fym-backs-exceptions.json with a reason")
    if len(bl) > exc.get('backlog_count_at_freeze', len(bl)):
        fails.append(f"backlog grew: {len(bl)} entries, {exc['backlog_count_at_freeze']} at the freeze (it may only shrink)")
    stale = sorted(x for x in bl if x in backs and kind(backs[x])[0] == 'real')
    return fails, {'counts': dict(n), 'by_brand': {b: dict(c) for b, c in by_brand.items()}, 'backlog_now_real': stale,
                   'visible': sum(c['of'] for c in by_brand.values())}


def main(a):
    if len(a) < 2 or a[1] in ('-h', '--help'): print(__doc__); return 2
    D, label = load_build(a[1])
    fails, info = check(D)
    c = info['counts']
    print(f"FYM BACKS {label}: {info['visible']} visible sets, {c.get('real', 0)} real, {c.get('backlog', 0)} on the frozen backlog, "
          f"{c.get('exception', 0)} flagged exceptions, {len(fails)} FAIL")
    if info['backlog_now_real']: print(f"INFO {len(info['backlog_now_real'])} backlog sets are now real (drop them from the backlog): {', '.join(info['backlog_now_real'][:12])}")
    if '--brands' in a:
        for b, x in sorted(info['by_brand'].items(), key=lambda kv: -kv[1].get('not_real', 0)):
            if x.get('not_real'): print(f"  {b}: {x['not_real']} not real of {x['of']} (flat {x.get('flat', 0)}, tiny {x.get('tiny', 0)}, none {x.get('none', 0)})")
    for f in fails: print('FAIL ' + f)
    if '--json' in a: json.dump({'label': label, 'fails': fails, **info}, open(a[a.index('--json') + 1], 'w'), indent=1)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
