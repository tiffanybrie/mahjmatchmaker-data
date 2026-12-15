#!/usr/bin/env python3
"""Money check gate (Dec 5 2026, after Main called a 1-of-3 read a "catch-up" and the Dec 4 close-out ran 14 hours late unseen).
Usage: money_check_gate.py <money-doc.json> [--now ISO] [--closeout] [--emails order-emails.json] [--hq-html PATH] [--no-render]
Reads one HQ money/<date> doc (ArtifactData/db export). FAILS (exit 1) when:
  - the newest checkLog entry does not name all three places (Marketplace, GoAffPro, tiffanybrie@ inbox / her screenshots);
  - lastCheck is more than 150 minutes old between 10:04am and 12:30am ET (runs are every 2 hours);
  - --closeout: the day is still partial or has orders with no amount ('missing' not empty).
  - ALWAYS (Dec 5 8:32pm, after HQ showed Bam Bird as 5 orders / $33.30 / $6.66 per order with 4 amounts unknown and no ask for her screenshots): every missing[] brand's row must carry unknown=<orders missing> so HQ shows '+N?' and a true per-order; and (--hq-now retired Dec 12: nothing goes to hq/now). ALWAYS (Dec 12): a brand with unknown orders never has commission 0, and renders '?' in COMMISSION and PER ORDER on the Money tab, with the day total '$X+ (N orders unknown)'.
A run or chat may say "money checked / closed" only when this prints PASS."""
import json, os, sys, datetime as dt
a = sys.argv; d = json.load(open(a[1])); d = d.get('data', d)
now = dt.datetime.fromisoformat(a[a.index('--now') + 1].replace('Z', '+00:00')) if '--now' in a else dt.datetime.now(dt.timezone.utc)
fails = []
RAW = json.loads(json.dumps(d))  # the render check uses the doc exactly as written
# Dec 12 (Main's root cause: missing[] written as a string + commission 0): missing[] entries must be {brand, count} objects.
for m in list(d.get('missing') or []):
    if not isinstance(m, dict): fails.append(f"missing[] has a string entry {m!r}: write {{'brand': ..., 'count': N}}")
d['missing'] = [m if isinstance(m, dict) else {'brand': str(m), 'count': 1} for m in (d.get('missing') or [])]
log = d.get('checkLog') or []
if not log: fails.append('no checkLog entry at all')
else:
    last = max(log, key=lambda x: x.get('at', '')); t = (last.get('read') or '').lower()
    miss = [n for n, keys in (('UpPromote Marketplace', ['marketplace']), ('GoAffPro', ['goaffpro']), ('tiffanybrie@ inbox / her screenshots', ['tiffanybrie', 'inbox', 'screenshot'])) if not any(k in t for k in keys)]
    if miss: fails.append(f"newest check ({last.get('at')}, {last.get('by')}) did not read: {', '.join(miss)}")
lc = d.get('lastCheck')
if lc:
    age = (now - dt.datetime.fromisoformat(lc.replace('Z', '+00:00'))).total_seconds() / 60
    et = now - dt.timedelta(hours=5); mins = et.hour * 60 + et.minute
    if d.get('date') == et.date().isoformat() and (mins >= 10 * 60 + 4 or mins <= 30) and age > 150: fails.append(f'last check is {age:.0f} minutes old (runs are every 2 hours): a run was missed')
else: fails.append('no lastCheck')
rows = {(b.get('brand') or ''): b for b in (d.get('brands') or [])}
for m in d.get('missing') or []:
    r = rows.get(m.get('brand'))
    if r is None: fails.append(f"{m.get('brand')}: in missing[] but has no brands row")
    # Dec 13: retired the 'set unknown=' rule. HQ (Dec 12) reads missing[] {brand,count} directly, so a partial row already shows '$X + ?'.
# Dec 7 2026 (Tiffany 1:34am: "I shouldn't have to pull in Mini Mahjer, it is readable thru my ShopMy but this request never seems to take"):
# brands whose amounts are on shopmy.us/payouts are NEVER left as '?' and never asked of her. Read ShopMy payouts instead.
SHOPMY_READABLE = ('mini mahjer',)
for m in d.get('missing') or []:
    if (m.get('brand') or '').lower() in SHOPMY_READABLE: fails.append(f"{m.get('brand')}: amount left as ? but it is on shopmy.us/payouts (her ShopMy, signed in in her Chrome). Read it there; never ask her for a screenshot")
# Dec 12 12:37am (Tiffany): the '?' lives on the Money tab ONLY. Nothing goes to hq/now and she is never asked for screenshots,
# so the old --hq-now 'needs an ask' check is retired (the flag is accepted and ignored).
# Dec 12 (Tiffany: Mahj Squad showed $0.00 COMMISSION and $0.00 PER ORDER with 1 order amount unknown):
# an unknown amount is written as unknownOrders=N with commission null (or the known part), NEVER 0.
def _unk(b):
    return max(int(b.get('unknownOrders') or 0), int(b.get('unknown') or 0), sum((int(m.get('count') or 1) if isinstance(m, dict) else 1) for m in (d.get('missing') or []) if ((m.get('brand') if isinstance(m, dict) else m) or '') == b.get('brand')))
for b in d.get('brands') or []:
    u = _unk(b); c = b.get('commission')
    if u and c is not None and c != '' and float(c) == 0: fails.append(f"{b.get('brand')}: {u} order(s) amount unknown but commission is 0. Write commission null (unknownOrders={u}); never 0 for an unknown")
# Dec 13 7:05pm (Tiffany, Amanda Toppe / Peach's): an order email that states a commission gets that amount written; '?' is only for
# emails with no amount (UpPromote-style). Input: --emails FILE, or docs/money/order-emails/<date>.json when present: a JSON list of
# {brand, commission, order?, sender?, read_at?} for every order email of the day that states "Commission $X" (Peach's, GoAffPro, ...).
_ef = a[a.index('--emails') + 1] if '--emails' in a else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs/money/order-emails', f"{d.get('date')}.json")
if os.path.exists(_ef):
    _em = json.load(open(_ef)); _by = {}
    for e in _em:
        if e.get('commission') not in (None, ''): _by.setdefault(e.get('brand') or '', []).append(float(e['commission']))
    for br, cs in _by.items():
        r = rows.get(br) or next((v for k, v in rows.items() if k.lower() == br.lower()), None)
        tot = round(sum(cs), 2)
        if r is None: fails.append(f"{br}: {len(cs)} order email(s) state commission ${tot:.2f} but the day has no {br} row"); continue
        c = r.get('commission'); u = _unk(r)
        if c in (None, '') or float(c) == 0: fails.append(f"{br}: order email(s) state commission ${tot:.2f} but the row shows {'?' if c in (None, '') else '$0'}. Write the amount from the email")
        elif u: fails.append(f"{br}: order email(s) state commission ${tot:.2f} but {u} order(s) are still '?'. An email with an amount is never '?'")
        elif float(c) + 0.005 < tot: fails.append(f"{br}: order emails state ${tot:.2f} commission, row has ${float(c):.2f}")
# Rendered check: open the HQ page (site/hq/hq-live.html, or --hq-html PATH) with this doc and FAIL if any brand with unknown
# orders renders without a '?' in COMMISSION (day table + report) and PER ORDER (report), or the day total lacks '+ (N order(s) unknown)'.
MOCK_JS = r"""(function(){ const D=window.__MOCK; function snap(l){return {docs:l.map(([id,d])=>({id,exists:true,data:()=>d}))};}
 function coll(n){ const q={orderBy(){return q},limit(){return q},where(){return q},onSnapshot(cb){ const l=Object.entries(D).filter(([k])=>k.startsWith(n+'/')&&k.split('/').length===2).map(([k,v])=>[k.split('/')[1],v]); setTimeout(()=>cb(snap(l)),30); return ()=>{}; },async get(){return snap([])},doc(id){return dp(n+'/'+id)}}; return q; }
 function dp(p){ return {onSnapshot(cb){ setTimeout(()=>cb({exists:!!D[p],id:p.split('/').pop(),data:()=>D[p]}),30); return ()=>{}; },async get(){return {exists:!!D[p],data:()=>D[p]}},async update(){},async set(){},collection(x){return coll(p+'/'+x)}}; }
 window.claude=Object.assign(window.claude||{},{use:async()=>({collection:coll,doc:dp,async append(){}})}); })();"""
PICK_JS = r"""([date,label]) => { const s=document.querySelector('#moneyPick'); if(s){ for(const o of s.options){ if(o.value.includes(date)||o.textContent.includes(label)){ s.value=o.value; s.dispatchEvent(new Event('change',{bubbles:true})); } } }
 const f=document.querySelector('#repFrom'), t=document.querySelector('#repTo'); if(f&&t){ f.value=date; t.value=date; t.dispatchEvent(new Event('change',{bubbles:true})); } }"""
def render_check():
    import os, pathlib, tempfile
    root = pathlib.Path(__file__).resolve().parents[2]
    hq = pathlib.Path(a[a.index('--hq-html') + 1]) if '--hq-html' in a else root / 'site/hq/hq-live.html'
    if not hq.exists(): return [f'render check: no HQ page at {hq}']
    unk = {}
    for b in d.get('brands') or []:
        c = b.get('commission'); u = _unk(b)
        kn = c is not None and c != '' and not (float(c) == 0 and u)
        if not kn: u = max(u, int(b.get('orders') or 0) or 1)
        if u: unk[b.get('brand')] = u
    html = hq.read_text().replace('<head>', '<head><script>window.__MOCK=' + json.dumps({'money/' + d.get('date', 'x'): RAW}) + ';</script><script>' + MOCK_JS + '</script>', 1)
    tmp = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False); tmp.write(html); tmp.close()
    from playwright.sync_api import sync_playwright
    out = []
    try:
        with sync_playwright() as p:
            try: br = p.chromium.launch()
            except Exception: br = p.chromium.launch(executable_path=next(str(x) for x in pathlib.Path('/opt/pw-browsers').glob('chromium-*/chrome-linux64/chrome')))
            pg = br.new_page(viewport={'width': 1280, 'height': 900})
            pg.goto('file://' + tmp.name); pg.wait_for_timeout(1500)
            if pg.query_selector('#t-money'): pg.click('#t-money'); pg.wait_for_timeout(800)  # Money renders when its tab opens
            pg.evaluate(PICK_JS, [d.get('date', ''), d.get('dateLabel') or '~~']); pg.wait_for_timeout(500)
            rows = 'rs=>rs.map(r=>[...r.cells].map(c=>c.textContent.trim()))'
            day = pg.eval_on_selector_all('#moneyRows tr', rows); rep = pg.eval_on_selector_all('#repRows tr', rows)
            kpi = pg.eval_on_selector('#moneyKpis', "e=>[...e.querySelectorAll('.v')].map(v=>v.textContent).join('\\n')") if pg.query_selector('#moneyKpis') else ''
            br.close()
    finally: os.unlink(tmp.name)
    def find(rs, brand): return next((r for r in rs if r and r[0].replace('NEC', '').strip().lower() == (brand or '').lower()), None)
    for brand, u in unk.items():
        r = find(day, brand)
        if r is None: out.append(f'{brand}: no row in the Money day table')
        elif '?' not in r[2]: out.append(f"{brand}: {u} order(s) unknown but day table COMMISSION renders '{r[2]}' (needs '?')")
        r = find(rep, brand)
        if r is None: out.append(f'{brand}: no row in the affiliate report')
        else:
            if '?' not in r[2]: out.append(f"{brand}: report COMMISSION renders '{r[2]}' (needs '?')")
            if '?' not in r[3]: out.append(f"{brand}: report PER ORDER renders '{r[3]}' (needs '?')")
    if unk:
        n = sum(unk.values()); want = f"+ ({n} order{'s' if n > 1 else ''} unknown)"
        if want not in ' '.join(kpi.split()): out.append(f"day total tile lacks '{want}': {(kpi.splitlines() or ['(empty)'])[0]}")
    return out
if '--no-render' not in a:
    try: fails += render_check()
    except ImportError: fails.append('render check needs playwright (pip install playwright); pass --no-render only for a data-only check')
if '--closeout' in a:
    if d.get('partial'): fails.append('day still marked partial')
    if d.get('missing'): fails.append('orders with no amount: ' + ', '.join(f"{m.get('brand')} x{m.get('count')}" for m in d['missing']))
# Brief 2026-12-15 item 6: every money check also shows the approval sweep (new partners approved but not onboarded). Shown, not counted:
# the money verdict stays about money.
try:
    import subprocess as _sp2
    _ap = _sp2.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'approval_sweep.py')], capture_output=True, text=True, timeout=20).stdout.strip()
    if _ap: print(_ap)
except Exception as _e: print('APPROVAL SWEEP DID NOT RUN: ' + str(_e)[:100])
print('MONEY CHECK GATE ' + d.get('date', '?') + ': ' + ('PASS' if not fails else 'FAIL\n  ' + '\n  '.join(fails)))
sys.exit(1 if fails else 0)
