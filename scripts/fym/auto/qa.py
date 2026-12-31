#!/usr/bin/env python3
"""FYM auto release, step 3 of 4: QA (scripts/fym/auto/RUNBOOK.md). Run by an INDEPENDENT reviewer (a subagent that did not build it).
Serves the gate dir of the new build and of the live build locally and drives both in Chromium:
  1. no page errors (390 and 1440 wide)          2. the footer reads the new version, once
  3. every added product draws: mat photo + thumb, tile photo + pile thumb, rack cut-out (real image, not a placeholder)
  4. 15 swipes on the mat deck of 4 tile sets: the top card always has its yes/no buttons
  5. regression: for the first 60 sets, the first 6 mats of each deck (new mats taken out) keep live's order
  6. screenshots for the reviewer's eyes: start screen, a new mat on a card, a new tile set, Table view
Writes $FYM_AUTO_WORK/qa/report.json and qa/*.png; prints QA PASS / QA FAIL lines. The reviewer still LOOKS at the screenshots.
Usage: python3 scripts/fym/auto/qa.py <new gate dir> <live gate dir>"""
import os, sys, json, asyncio, threading, functools, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from playwright.async_api import async_playwright

NEW, LIVE = sys.argv[1], sys.argv[2]; OUT = WORK + '/qa'; os.makedirs(OUT, exist_ok=True)
SUM = jload(WORK + '/summary.json'); ADDED = SUM['added']; NEWV = SUM['version']


def serve(d, port):
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d)
    H.log_message = lambda *a: None
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), H); s.daemon_threads = True   # any free port
    threading.Thread(target=s.serve_forever, daemon=True).start(); return s


PN = serve(NEW, 0).server_address[1]; PL = serve(LIVE, 0).server_address[1]
F = []; INFO = []
DECK = """(n)=>{const out={};const L=D.sets.map((s,i)=>i).filter(i=>!D.sets[i].hid).slice(0,n);const NEWK=new Set(%s);
 for(const i of L){S.set=i;let d=[];try{d=(typeof matDeck==='function'?matDeck():[]).map(x=>typeof x==='string'?x:(x&&x.k)||x)}catch(e){d=['ERR '+e]}
  out[D.sets[i].slug]=d.filter(k=>!NEWK.has(k)).slice(0,40)}return out}"""


FSP = os.environ.get('FYM_FSP', '/tmp/fymfsp'); ST = state()


async def local(route):
    # jsDelivr / raw GitHub URLs of FYM release files -> the local copies (fym-site-preview checkout, this run's out/ folder)
    u = route.request.url.split('?')[0]
    if u.startswith('http://127.0.0.1'): return await route.continue_()
    fp = None
    m = re.search(r'/(V\d+(?:PIN|RAW))/(.+)$', u)
    if m: fp = os.path.join(WORK, 'out', ST['folder'], m.group(2))
    else:
        m = re.search(r'/site-app/([^/]+)/(.+)$', u)
        if m:
            fp = os.path.join(WORK, 'out', m.group(1), m.group(2))
            if not os.path.exists(fp): fp = os.path.join(FSP, 'site-app', m.group(1), m.group(2))
    if fp and os.path.isfile(fp): return await route.fulfill(path=fp)
    # Dec 23: the live page's split files (rk/s0.json ...) are only on jsDelivr; answering 404 made every live deck fail and the
    # regression step compare nothing while reporting "0 changed". A file pinned to a full commit is published and immutable: fetch it.
    if re.search(r'(?:@|/)[0-9a-f]{40}/site-app/', u): return await route.continue_()
    return await route.fulfill(status=404, body='')


async def page(b, url, w):
    ctx = await b.new_context(viewport={'width': w, 'height': 844 if w < 500 else 900})
    await ctx.route('**/*', local)   # never wait on the network: the release's files are not published yet
    pg = await ctx.new_page(); await pg.route('https://script.google.com/**', lambda r: r.abort()); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    await pg.goto(url, wait_until='load', timeout=180000); await pg.wait_for_timeout(9000)
    return ctx, pg, errs


async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=['--no-sandbox'])
        except Exception:   # the pip Playwright can expect a newer browser build than the one installed here
            b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox', '--headless'])
        for w in ((390, 1440) if '--regression-only' not in sys.argv else ()):
            ctx, pg, errs = await page(b, f'http://127.0.0.1:{PN}/index.html', w)
            foot = await pg.evaluate("()=>(document.body.innerText.match(/Find Your Mat-ch \\d+\\.\\d+\\.\\d+/g)||[])")
            if not foot or any(x != 'Find Your Mat-ch ' + NEWV for x in foot): F.append(f'[{w}] footer version: {foot}')
            await pg.screenshot(path=f'{OUT}/start-{w}.png')
            # 3. every added product draws
            res = await pg.evaluate("""async (A)=>{const real=s=>new Promise(ok=>{if(!s){ok('none');return}const im=new Image();im.onload=()=>ok(im.naturalWidth>40&&!String(im.src).startsWith('data:image/svg')?'ok':'tiny '+im.naturalWidth);im.onerror=()=>ok('error');im.src=s});
              const wait=async k=>{for(let t=0;t<60;t++){const v=IMG[k];if(v&&!String(v).startsWith('data:image/svg'))return v;await new Promise(r=>setTimeout(r,250))}return IMG[k]};const out={};
              for(const a of A){let r=[];try{
                if(a.kind==='Mat'){const m=M[a.key];if(!m){out[a.key]='missing';continue}r.push(await real(await wait(m.th)));const f=MC[m.f];const k=(f||'').match(/data-fym=%27([^%]+)%27/);r.push(await real(k?await wait(k[1]):f))}
                else if(a.kind==='Tile set'){const t=T[a.key];if(!t){out[a.key]='missing';continue}r.push(await real(t.full));r.push(await real(await wait(t.pile)))}
                else {const x=R[a.key];if(!x){out[a.key]='missing';continue}r.push(await real(await wait(x.im)))}
              }catch(e){r.push('ERR '+e)}out[a.key]=r.join(',')}return out}""", [{'kind': a['kind'], 'key': a['key']} for a in ADDED])
            bad = {k: v for k, v in res.items() if any(x != 'ok' for x in v.split(','))}
            if bad: F.append(f'[{w}] added products not drawing: {len(bad)} ' + json.dumps(dict(list(bad.items())[:8])))
            INFO.append(f'[{w}] added products drawing: {len(res) - len(bad)} of {len(res)}')
            # 4. swipes: top card keeps its buttons
            # The app's card buttons answer pointerdown (not click); a set is picked the way the tile picker does it.
            # Swipe X only: a heart on a mat LOCKS it (the app moves on to racks and hides the mat buttons on purpose), so the
            # Dec 17 version that pressed heart first failed on live too. Each swipe waits up to 4 s for the next card's buttons
            # (the app adds them on a 1.5 s heal tick). The deck running out is not a miss.
            sw = await pg.evaluate("""async (n)=>{let miss=0,done=0,end=0,err='',log=[];const tick=ms=>new Promise(r=>setTimeout(r,ms));
              const btn=async()=>{for(let k=0;k<20;k++){const b=document.querySelector('#s-mats .deck #top-m .r2yn.no');if(b)return b;
                if(!document.querySelector('#s-mats .deck #top-m'))return 'end';await tick(200)}return null};
              try{const V=D.sets.map((s,i)=>i).filter(i=>!D.sets[i].hid);for(const i of [V[0],V[Math.floor(V.length/3)],V[Math.floor(2*V.length/3)],V[V.length-1]]){
                resetFrom(1);S.set=i;resetFrom(2);renderAll();await tick(1200);
                for(let j=0;j<n;j++){const y=await btn();if(y==='end'){end++;break}if(!y){miss++;log.push([D.sets[i].slug,j]);break}
                  y.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));done++;await tick(400)}}}catch(e){err=String(e)}return {miss,done,end,err,log}}""", 15)
            if sw.get('miss') or sw.get('done', 0) < 40: F.append(f'[{w}] swipes: the top card lost its buttons {sw}')
            INFO.append(f'[{w}] swipes {sw}')
            if sw.get('err'): F.append(f'[{w}] swipe run error: {sw["err"]}')
            await pg.screenshot(path=f'{OUT}/after-swipes-{w}.png')
            if errs: F.append(f'[{w}] page errors: {errs[:5]}')
            await ctx.close()
        # 5. regression vs live
        newk = json.dumps([a['key'] for a in ADDED])
        decks = []
        for port in (PN, PL):
            ctx, pg, errs = await page(b, f'http://127.0.0.1:{port}/index.html', 390)
            try: decks.append(await pg.evaluate(DECK % newk, 60))
            except Exception as e: decks.append({'ERR': str(e)[:200]})
            await ctx.close()
        dn, dl = decks
        json.dump({'new': dn, 'live': dl}, open(OUT + '/decks.json', 'w'))
        # the first 6 mats of every set's deck (new mats taken out) stay in live's order: the rankers place new mats, they do not
        # reshuffle what shoppers already see first. Deeper shifts (stock changes, brand spacing around a new mat) are expected.
        diff = [k for k in dl if k in dn and [x for x in dn[k] if x in dl[k][:6]][:6] != [x for x in dl[k][:6] if x in dn[k]]]
        INFO.append(f'regression: {len(dl)} set decks compared, {len(diff)} changed in their first 6 mats once the new mats are taken out')
        bad = [k for side in (dn, dl) for k, v in (side.items() if isinstance(side, dict) else []) if not v or any(str(x).startswith('ERR') for x in v)]
        if bad: F.append(f'regression: {len(bad)} decks did not load (e.g. {bad[:3]}: ' + json.dumps(dl.get(bad[0]) if isinstance(dl, dict) else dl)[:160] + ')')
        if 'ERR' in dn or 'ERR' in dl or not dl: F.append('regression could not read decks: ' + json.dumps(dn)[:200] + json.dumps(dl)[:200])
        elif len(diff) > len(dl) * .1: F.append(f'regression: {len(diff)} of {len(dl)} set decks changed in their first 6 mats, e.g. {diff[:5]}')
        if '--regression-only' in sys.argv: await b.close(); return
        # 6. look-at screenshots: each new product in the browser's own photo, a few at a time
        ctx, pg, errs = await page(b, f'http://127.0.0.1:{PN}/index.html', 1440)
        html = '<html><body style="font:14px sans-serif;display:flex;flex-wrap:wrap;gap:10px">' + ''.join(
            f'<figure style="width:220px;margin:0"><img id="i{n}" style="width:220px;height:220px;object-fit:contain;background:#f6f1ec"><figcaption>{a["kind"]} · {a["brand"]} · {a["name"][:60]}</figcaption></figure>' for n, a in enumerate(ADDED)) + '</body></html>'
        await pg.evaluate("""async ([A,H])=>{const keep={};document.open();document.write(H);document.close();for(let n=0;n<A.length;n++){const a=A[n];let s='';
            const wait=async k=>{for(let t=0;t<60;t++){const v=IMG[k];if(v&&!String(v).startsWith('data:image/svg'))return v;await new Promise(r=>setTimeout(r,200))}return IMG[k]};
            if(a.kind==='Mat'){const f=MC[M[a.key].f]||'';const k=f.match(/data-fym=%27([^%]+)%27/);s=k?await wait(k[1]):f}else if(a.kind==='Tile set')s=T[a.key].full;else s=await wait(R[a.key].im);document.getElementById('i'+n).src=s}}""",
                          [[{'kind': a['kind'], 'key': a['key']} for a in ADDED], html])
        await pg.wait_for_timeout(4000)
        await pg.screenshot(path=f'{OUT}/added-products.png', full_page=True)
        await ctx.close(); await b.close()


asyncio.run(main())
rep = {'version': NEWV, 'fail': F, 'info': INFO, 'shots': sorted(os.listdir(OUT))}
jsave(OUT + '/report.json', rep)
for x in INFO: print('QA INFO', x)
for x in F: print('QA FAIL', x)
print('QA', 'PASS' if not F else f'FAIL ({len(F)})', '- now LOOK at', OUT + '/*.png before saying SHIP')
sys.exit(1 if F else 0)
