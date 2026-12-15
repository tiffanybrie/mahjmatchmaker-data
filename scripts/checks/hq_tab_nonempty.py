#!/usr/bin/env python3
"""HQ tabs are never silently empty (Tiffany Dec 13 7:22pm + ~10pm: Social tab blank, Albums blank,
"why do I keep finding things in HQ completely empty?", reader album requests not visible).

Static (always, no data needed):
  S1  every db listener in the HQ page reports its error (no `,()=>{})` error handler on an onSnapshot)
  S2  the page has the tab watchdog (__watch) and the on-tab error line (.tabfail)
Rendered (with a data dump: --dump coll=FILE ... = db_list(as_file) outputs, e.g. hq=a.txt posts=b.txt needs=c.txt):
  R1  every tab a Now card sends her to (card.tab, a '#tab' url, or text 'Social tab' etc.) plus Albums,
      Social, Money and Now: renders MORE than its static text, with no .tabfail line and no page error
  R2  a Now card whose button is HQ's own url with no #tab FAILs (it reopens HQ on some other tab)
  R3  Albums shows the reader album requests open, when hq/albumRequests has items
Writes docs/status/hq-tabs.json. Exit 1 on FAIL.
Usage: hq_tab_nonempty.py [--hq-html site/hq/hq-live.html] [--shot DIR (full-page png per tab, real data)] [--dump hq=F posts=F needs=F ...]
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
HQ_URL_ID = 'Cor6pKtesou4mFRQ41P6Ye'
TABS = ['now', 'launch', 'albums', 'social', 'done', 'later', 'shopmy', 'money', 'aff', 'watch', 'google', 'seo', 'builder', 'pfb', 'notes']
a = sys.argv[1:]
hq = a[a.index('--hq-html') + 1] if '--hq-html' in a else os.path.join(ROOT, 'site/hq/hq-live.html')
shot = a[a.index('--shot') + 1] if '--shot' in a else None
if shot: del a[a.index('--shot'):a.index('--shot') + 2]
dumps = a[a.index('--dump') + 1:] if '--dump' in a else []
html = open(hq).read()
F, OK = [], []

# S1 / S2
bad = [m.group(1) for m in re.finditer(r"db\.(?:doc|collection)\('([^']*)'\)\.onSnapshot\(", html)
       if ',()=>{})' in html[m.end():html.find('\n', m.end())] and '__err(' not in html[m.end():html.find('\n', m.end())]]
(F if bad else OK).append(f"S1 listeners that swallow errors: {', '.join(bad)}" if bad else 'S1 every listener reports its error')
if '__watch(' not in html or 'tabfail' not in html: F.append('S2 tab watchdog / on-tab error line missing (HQ Dec 14 patch lost?)')
else: OK.append('S2 watchdog + on-tab error line present')

def load(files):
    D = {}
    for spec in files:
        coll, f = spec.split('=', 1)
        for line in open(f):
            if '{' not in line: continue
            try: o = json.loads(line[line.find('{'):])
            except Exception: continue
            if 'id' not in o: continue
            D[coll + '/' + o['id']] = o.get('data')
    return D

if dumps:
    D = load(dumps)
    now = D.get('hq/now') or {}
    want = {'albums', 'social', 'money', 'now'}
    for k in ('vip', 'ten'):
        for c in now.get(k) or []:
            t = c.get('tab'); u = str(c.get('url') or '')
            m = re.search(r'#([a-z]+)$', u)
            if m and m.group(1) in TABS: t = t or m.group(1)
            if not t:
                m2 = re.match(r'\s*(\w+) tab\b', str(c.get('text') or ''), re.I)
                if m2 and m2.group(1).lower() in TABS: t = m2.group(1).lower()
            if HQ_URL_ID in u and not m:
                F.append(f"R2 Now card {c.get('id')}: button is HQ's own url with no #tab (opens HQ, not the {t or '?'} tab); give it tab:'{t or '?'}' and no url")
            if t: want.add(t)
    from playwright.sync_api import sync_playwright
    MOCK_JS = open(os.path.join(ROOT, 'scripts/checks/money_check_gate.py')).read().split('MOCK_JS = r"""')[1].split('"""')[0]
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        def run(data):
            pg = b.new_page(viewport={'width': 390, 'height': 900}); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            pg.add_init_script('window.__MOCK=' + json.dumps(data) + ';' + MOCK_JS)
            pg.goto('file://' + os.path.abspath(hq)); pg.wait_for_timeout(8000)
            out = {}
            for t in sorted(want):
                pg.evaluate(f"(document.getElementById('t-{t}')||{{click(){{}}}}).click()"); pg.wait_for_timeout(7000)
                out[t] = pg.evaluate(f"""(()=>{{const pn=document.getElementById('p-{t}'); if(!pn) return null; const b=pn.querySelector('.tabfail'); const rc=document.getElementById('reqCard');
                    return {{len:pn.innerText.length, fail:b?b.textContent:null, req:rc?{{hidden:rc.hidden,open:rc.open,n:(document.getElementById('reqList')||{{children:[]}}).children.length}}:null}}}})()""")
                if shot and data: os.makedirs(shot, exist_ok=True); pg.screenshot(path=os.path.join(shot, f'hq-{t}.png'), full_page=True)
            pg.close(); return out, errs
        base, _ = run({})
        got, errs = run(D)
        b.close()
    for t in sorted(want):
        g, z = got.get(t), base.get(t)
        if g is None: F.append(f'R1 {t}: no such tab panel'); continue
        extra = g['len'] - (z['len'] if z else 0)
        if g['fail']: F.append(f"R1 {t}: shows '{g['fail']}'")
        elif extra <= 40: F.append(f'R1 {t}: renders nothing beyond its static text ({g["len"]} vs {z["len"] if z else 0} chars)')
        else: OK.append(f'R1 {t}: {extra} chars of content')
    if errs: F.append('R1 page errors: ' + ' | '.join(errs[:3]))
    nreq = len((D.get('hq/albumRequests') or {}).get('items') or [])
    r = (got.get('albums') or {}).get('req')
    if nreq and (not r or r['hidden'] or not r['open'] or r['n'] != nreq): F.append(f'R3 reader album requests: {nreq} in hq/albumRequests, Albums shows {r}')
    elif nreq: OK.append(f'R3 reader album requests: {nreq} shown, open')
else:
    OK.append('rendered checks skipped (no --dump given)')

st = os.path.join(ROOT, 'docs/status/hq-tabs.json')
import datetime as dt
json.dump({'at': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'hq_html': os.path.relpath(hq, ROOT), 'rendered': bool(dumps), 'fails': F, 'ok': OK}, open(st, 'w'), indent=1)
print('HQ TABS NON-EMPTY: ' + ('FAIL' if F else 'PASS'))
for x in F: print('  FAIL ' + x)
for x in OK: print('  ok   ' + x)
sys.exit(1 if F else 0)
